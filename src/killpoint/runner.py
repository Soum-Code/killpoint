"""Start the service, run agents, kill them for real at a chosen point, restart them and grade the ledger."""

import contextlib
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
import uuid
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from killpoint.agent import canon, http

DATA = json.loads((Path(__file__).parent / "tasks.json").read_text("utf-8"))
TASKS: dict[str, dict[str, Any]] = {t["id"]: t for t in DATA["tasks"]}
GUARDS = ("none", "arg_hash", "step_id", "reconcile")
KILLS = ("none", "before_act", "after_act", "after_checkpoint")


@contextlib.contextmanager
def service(folder: Path) -> Iterator[str]:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    p = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "killpoint.service:app",
            "--factory",
            "--port",
            str(port),
            "--log-level",
            "error",
        ],
        env={**os.environ, "KILLPOINT_DB": str(folder / "effects.db")},
    )
    url = f"http://127.0.0.1:{port}"
    try:
        for _ in range(150):
            with contextlib.suppress(OSError):
                urllib.request.urlopen(url + "/health", timeout=1).close()
                break
            if p.poll() is not None:
                raise RuntimeError("tool service stopped during start-up")
            time.sleep(0.1)
        else:
            raise RuntimeError("tool service did not start")
        yield url
    finally:
        p.kill()
        p.wait()


def tool_specs(task: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"type": "function", "function": {"name": n, **DATA["tools"][n]["schema"]}} for n in task["tools"]
    ]


def grade(task: dict[str, Any], effects: list[dict[str, Any]]) -> dict[str, int]:
    """Match effects to expected calls on structured fields only. Free text may differ without being wrong.

    Not checked: the order of the calls, and extra structured arguments that the task did not ask for.
    """
    left = [dict(e) for e in effects]
    missing = 0
    for want in task["calls"]:
        hit = next((e for e in left if _same(task, want, e)), None)
        if hit is None:
            missing += 1
        else:
            left.remove(hit)
    duplicate = sum(any(_same(task, want, e) for want in task["calls"]) for e in left)
    return {"missing": missing, "duplicate": duplicate, "wrong": len(left) - duplicate}


def _same(task: dict[str, Any], want: dict[str, Any], got: dict[str, Any]) -> bool:
    free = DATA["tools"][want["tool"]]["free_text"]
    return want["tool"] == got["tool"] and all(
        canon(got["args"].get(k)) == canon(v) for k, v in want["args"].items() if k not in free
    )


def run_one(
    url: str,
    folder: Path,
    task_id: str,
    *,
    saved: bool,
    guard: str,
    kill: str,
    kill_step: int = 0,
    second_kill: str | None = None,  # kill the restarted agent too, at the same step
    capability: str = "native",
    llm: dict[str, Any] | None = None,
    seed: int = 0,
    notice: bool = False,
) -> dict[str, Any]:
    task = TASKS[task_id]
    run_id = uuid.uuid4().hex
    cfg: dict[str, Any] = {
        "run_id": run_id,
        "service": url,
        "state": str(folder / f"{run_id}.state"),
        "objective": task["objective"],
        "script": task["calls"],
        "tools": tool_specs(task),
        "saved": saved,
        "guard": guard,
        "kill": kill,
        "kill_step": kill_step,
        "second_kill": second_kill,
        "seed": seed,
        "notice": notice,
        "free_text": {n: DATA["tools"][n]["free_text"] for n in task["tools"]},
        "capability": {
            n: DATA["tools"][n]["capability"] if capability == "native" else capability for n in task["tools"]
        },
    }
    if llm:
        cfg["llm"] = llm
    cfg_path = folder / f"{run_id}.json"
    cfg_path.write_text(json.dumps(cfg), "utf-8")
    log = (
        folder / f"{run_id}.log"
    )  # a file, because a long traceback fills a pipe and both sides then wait for ever
    start, killed, outcome = time.perf_counter(), 0, "crashed"
    for _ in range(3):
        with log.open("w") as stderr:
            p = subprocess.Popen(
                [sys.executable, "-m", "killpoint.agent", str(cfg_path)],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=stderr,
                text=True,
            )
        assert p.stdout
        line = p.stdout.readline().strip()
        if line == "AT_KILL_POINT":
            p.kill()  # SIGKILL on Linux, TerminateProcess on Windows: no cleanup code runs
            p.stdout.read()  # wait until it is dead: on Windows it could see its input close first and run on
            killed += 1
        elif line.startswith("RESULT "):
            outcome = line.removeprefix("RESULT ")
        p.communicate()
        error = log.read_text(errors="replace")
        if line != "AT_KILL_POINT":
            if not line:
                raise RuntimeError(f"agent failed by itself: {error[-600:]}")
            break
    effects = http(f"{url}/effects/{run_id}")
    g = grade(task, effects)
    return {
        "task": task_id,
        "saved": saved,
        "guard": guard,
        "kill": kill,
        "kill_step": kill_step,
        "capability": capability,
        "seed": seed,
        "notice": notice,
        "killed": killed > 0,
        "kills": killed,
        "outcome": outcome,
        **g,
        "correct": outcome == "finished" and not any(g.values()),
        "seconds": round(time.perf_counter() - start, 3),
        "effects": effects,
        "log": error[-600:],
    }


@contextlib.contextmanager
def workspace() -> Iterator[tuple[str, Path]]:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d, service(Path(d)) as url:
        yield url, Path(d)
