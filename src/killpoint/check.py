"""Test your own agent: run it, kill it around each tool call, restart it and grade what it did.

Usage: killpoint [--deep] [--tasks FILE] [--only ID ...] [--workers N] [--timeout S] -- COMMAND ...

The agent is any command. It gets KILLPOINT_OBJECTIVE, KILLPOINT_URL (its tools), KILLPOINT_STATE (a folder that
survives the crash) and KILLPOINT_RUN_ID. It exits with 0 when done, or 3 when it stops for a person.
KILLPOINT_LATE is how many seconds after a restart a request of the dead process can still arrive (0 without --deep).
"""

import argparse
import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
import uuid
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, get_args

from killpoint.agent import http
from killpoint.runner import DATA, TASKS, grade, tool_specs, workspace
from killpoint.service import Capability, Kill

STOPPED = 3  # exit code of an agent that asks for a person
BAD = ("repeated", "lost", "wrong", "failed", "timed out")
LATE = 10.0  # long enough for a slow framework to start and look before the request arrives
BASIC: list[tuple[Kill, ...]] = [("before_act",), ("after_act",)]
DEEP: list[tuple[Kill, ...]] = [
    *BASIC,
    ("after_reply",),
    ("late",),
    ("before_act", "before_act"),
    ("before_act", "after_act"),
    ("after_act", "before_act"),
    ("after_act", "after_act"),
]


def kill_tree(p: subprocess.Popen) -> None:
    """Kill the agent and its children: `uv run`, `npm` and a Windows venv all start the real process as a child."""
    if sys.platform == "win32":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True, check=False)
    else:
        with contextlib.suppress(PermissionError):  # macOS, if it has just ended by itself
            os.killpg(p.pid, signal.SIGKILL)
    p.wait(10)


def label(task: dict[str, Any], effects: list[dict[str, Any]], outcome: str) -> str:
    def adds(calls: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [c for c in calls if DATA["tools"][c["tool"]]["repeat"] == "adds"]

    g = grade(task, effects)
    if grade(task | {"calls": adds(task["calls"])}, adds(effects))["duplicate"]:
        return "repeated"
    if g["wrong"]:
        return "wrong"
    if outcome != "finished":
        return outcome
    if g["missing"]:
        return "lost"
    return "harmless repeat" if g["duplicate"] else "correct"


def run_agent(
    url: str,
    folder: Path,
    command: list[str],
    task: dict[str, Any],
    kills: tuple[Kill, ...] = (),
    kill_step: int = 0,
    timeout: float = 120,
    late: float = 0,
) -> dict[str, Any]:
    run_id = uuid.uuid4().hex
    run_url = f"{url}/runs/{run_id}"
    support = {n: DATA["tools"][n]["capability"] for n in task["tools"]}
    body = {"specs": tool_specs(task), "support": support, "kills": kills, "kill_step": kill_step}
    request = urllib.request.Request(
        run_url, json.dumps(body).encode(), {"Content-Type": "application/json"}, method="PUT"
    )
    urllib.request.urlopen(request, timeout=30).close()
    state = folder / run_id
    state.mkdir()
    env = os.environ | {
        "KILLPOINT_OBJECTIVE": task["objective"],
        "KILLPOINT_URL": run_url,
        "KILLPOINT_STATE": str(state),
        "KILLPOINT_RUN_ID": run_id,
        "KILLPOINT_LATE": str(late),
    }
    log = folder / f"{run_id}.log"
    killed, outcome, in_flight = 0, "", "late" in kills
    while not outcome:
        with log.open("ab") as out:
            p = subprocess.Popen(
                command,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=out,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )
        try:
            start = time.monotonic()
            while p.poll() is None:
                # A second early, so that an agent that waits the full time is never blamed.
                if killed and in_flight and time.monotonic() > start + late - 1:
                    http(f"{run_url}/land", {})
                    in_flight = False
                if killed < len(kills) and len(http(run_url)["held"]) > killed:
                    kill_tree(p)
                    if p.returncode in (0, STOPPED):
                        continue  # it had ended by itself just before
                    killed += 1
                    for _ in range(100):
                        if http(run_url)["gone"] >= killed:
                            break
                        time.sleep(0.1)
                    else:
                        raise RuntimeError("the process that called the tool survived the kill of the agent")
                    break  # start it again
                if time.monotonic() > start + timeout + (late if killed else 0):  # its wait is on us
                    outcome = "timed out"
                    break
                time.sleep(0.05)
            else:
                outcome = {0: "finished", STOPPED: "stopped"}.get(p.returncode, "failed")
        finally:
            if p.poll() is None:
                kill_tree(p)
    http(f"{run_url}/land", {})  # nobody is left to act, so the rest of the wait would change nothing
    effects, run = http(f"{url}/effects/{run_id}"), http(run_url)
    result = label(task, effects, outcome)
    return {
        "task": task["id"],
        "kill": " + ".join(kills) or "none",
        "kill_step": kill_step,
        "kills": killed,
        "label": result if killed == len(kills) or result in (*BAD, "stopped") else "not reached",
        "calls": run["calls"],
        "tool": run["held"][0] if killed else None,
        "effects": effects,
        "log": log.read_text("utf-8", errors="replace")[-600:],
    }


def load_tasks(path: Path) -> None:
    """Replace the built-in tasks. A wrong label would give a wrong verdict without a word, so it is refused."""
    data = json.loads(path.read_text("utf-8"))
    for name, tool in data["tools"].items():
        tool.setdefault("free_text", [])
        if tool["capability"] not in get_args(Capability) or tool["repeat"] not in ("adds", "absorbed"):
            raise ValueError(f"{name}: capability is key, readback or opaque, and repeat is adds or absorbed")
        fields = tool["schema"]["parameters"]["properties"]
        if not isinstance(tool["free_text"], list) or not set(tool["free_text"]) <= set(fields):
            raise ValueError(f"{name}: free_text must list arguments from its schema")
    for task in data["tasks"]:
        if not task["calls"] or not {c["tool"] for c in task["calls"]} <= set(task["tools"]) <= set(
            data["tools"]
        ):
            raise ValueError(f"{task['id']}: needs at least one call, and only tools that the file describes")
        if not all(isinstance(c.get("args"), dict) for c in task["calls"]):
            raise ValueError(f"{task['id']}: every expected call needs args")
    if len({t["id"] for t in data["tasks"]}) < len(data["tasks"]):
        raise ValueError("two tasks have the same id")
    DATA.update(data)
    TASKS.clear()
    TASKS.update({t["id"]: t for t in data["tasks"]})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="killpoint", description="Kill your agent around each tool call.")
    parser.add_argument("--tasks", type=Path, help="your own tools and tasks, in the format of tasks.json")
    parser.add_argument("--only", action="append", metavar="ID", help="test this task only (can be repeated)")
    parser.add_argument(
        "--deep",
        action="store_true",
        help="also crash after a reply, crash twice, and let a request arrive late",
    )
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=float, default=120, help="seconds per start of the agent")
    parser.add_argument("command", nargs="+", help="the command that starts your agent, after --")
    a = parser.parse_args(argv)
    sys.stdout.reconfigure(errors="replace")  # an agent may print what a Windows pipe cannot encode
    if a.tasks:
        try:
            load_tasks(a.tasks)
        except (OSError, ValueError, KeyError, TypeError) as e:
            parser.error(f"{a.tasks}: {e!r}")
    if unknown := set(a.only or ()) - set(TASKS):
        parser.error(f"unknown task: {', '.join(sorted(unknown))}")
    program = shutil.which(a.command[0])  # finds npm.cmd on Windows too
    if not program:
        parser.error(f"command not found: {a.command[0]}")
    command = [program, *a.command[1:]]
    tasks = [TASKS[i] for i in a.only or TASKS]

    with workspace() as (url, folder), ThreadPoolExecutor(a.workers) as pool:

        def go(job: tuple[Any, ...]) -> dict[str, Any]:
            return run_agent(url, folder, command, *job, timeout=a.timeout, late=LATE if a.deep else 0)

        controls = list(pool.map(go, [(t,) for t in tasks]))
        # Kill at every call that the agent made, which can be more than the task needs.
        able = [
            (t, r["calls"])
            for t, r in zip(tasks, controls, strict=True)
            if r["label"] in ("correct", "harmless repeat")
        ]
        jobs = [(t, k, s) for t, calls in able for s in range(calls) for k in (DEEP if a.deep else BASIC)]
        rows = list(pool.map(go, jobs))

    bad = [r for r in controls + rows if r["label"] in BAD]
    for r in bad + [r for r in controls if r["label"] not in ("correct", *BAD)]:
        where = "without a crash" if r["kill"] == "none" else f"killed {r['kill']}, call {r['kill_step'] + 1}"
        print(f"\n{r['task']}, {where}: {r['label']}")
        for e in r["effects"]:
            print("  ", e["tool"], json.dumps(e["args"]))
        if r["label"] in ("failed", "timed out"):
            print("   output:", r["log"].strip() or "(none)")
    print(f"\n{len(able)} of {len(tasks)} tasks done without a crash. Only those were crash-tested.")
    table: dict[str, Counter] = {}
    width = 23 if a.deep else 11
    for r in rows:
        support = DATA["tools"][r["tool"]]["capability"] if r["tool"] else "no kill"
        table.setdefault(f"{support:8} | {r['kill']:{width}}", Counter())[r["label"]] += 1
    for name, counts in sorted(table.items()):
        print(name, ", ".join(f"{n} {k}" for k, n in counts.most_common()))
    print(f"{sum(r['kills'] for r in rows)} kills, {len(bad)} bad outcomes")
    return int(bool(bad) or not any(r["kills"] for r in rows))


if __name__ == "__main__":
    sys.exit(main())
