"""Live arm: a real model decides, a real kill interrupts it, and the restarted process decides again.

Usage: python evals/live.py <openai base url> <model[,model...]> <output folder> [seeds] [workers] [task limit]

Gate: use the first listed model that gets at least 60% of the tasks right with no crash (greedy, one run each).
Part 1, resampling: freeze the conversation before each side effect and ask for the same decision many times.
Part 2, kills: kill after the action, before the checkpoint, and compare saved with regenerated decisions.
"""

import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from killpoint.agent import decide
from killpoint.runner import TASKS, run_one, tool_specs, workspace

SAMPLES = 10
GATE = 0.60
# A guard is only given the tool support it needs, so a failure here is about the decision and not the tool.
GUARDED = (("none", "opaque"), ("arg_hash", "key"), ("step_id", "key"), ("reconcile", "readback"))


def passes_gate(llm: dict, tasks: list[str], pool: ThreadPoolExecutor, out: Path) -> bool:
    kw = {"saved": False, "guard": "none", "kill": "none", "llm": llm | {"temperature": 0.0}}
    with workspace() as ws:

        def one(t: str) -> dict:
            try:
                return run_one(*ws, t, **kw)
            except (RuntimeError, OSError) as e:
                return {"task": t, "correct": False, "error": repr(e)}

        rows = list(pool.map(one, tasks))
    out.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    rate = sum(r["correct"] for r in rows) / len(rows)
    errors = [r["error"] for r in rows if "error" in r]
    print(
        "gate",
        llm["model"],
        round(rate, 3),
        *([len(errors), "errors, first:", errors[0]] if errors else []),
        flush=True,
    )
    return rate >= GATE


def resample(llm: dict, tasks: list[str], pool: ThreadPoolExecutor, out: Path) -> None:
    jobs = [
        (t, step, temp, notice, i)
        for t in tasks
        for step in range(len(TASKS[t]["calls"]))
        for temp in (0.0, 0.7)
        for notice in (False, True)
        for i in range(SAMPLES)
    ]

    def one(job: tuple) -> dict:
        t, step, temp, notice, i = job
        cfg = {
            "llm": llm | {"temperature": temp},
            "tools": tool_specs(TASKS[t]),
            "objective": TASKS[t]["objective"],
            "seed": i,
            "notice": notice,
        }
        row = {"task": t, "step": step, "temperature": temp, "notice": notice, "sample": i}
        try:
            return row | {
                "call": decide(cfg, {"done": TASKS[t]["calls"][:step], "attempt": 1, "resumed_at": step})
            }
        except OSError as e:
            return row | {"error": repr(e)}

    with out.open("w", encoding="utf-8") as f:
        for row in pool.map(one, jobs):
            f.write(json.dumps(row) + "\n")


def kills(llm: dict, tasks: list[str], seeds: int, pool: ThreadPoolExecutor, out: Path) -> None:
    jobs = []
    for seed in range(seeds):
        for temp in (0.0, 0.7):
            for t in tasks:
                step = seed % len(TASKS[t]["calls"])
                jobs.append(
                    (
                        t,
                        temp,
                        {
                            "saved": False,
                            "guard": "none",
                            "kill": "none",
                            "seed": seed,
                            "capability": "opaque",
                        },
                    )
                )
                for guard, cap in GUARDED:
                    for saved in (False, True):
                        for notice in (False, True):
                            if saved and notice:
                                continue  # a saved decision is replayed without asking the model, so the notice is moot
                            jobs.append(
                                (
                                    t,
                                    temp,
                                    {
                                        "saved": saved,
                                        "guard": guard,
                                        "kill": "after_act",
                                        "kill_step": step,
                                        "seed": seed,
                                        "capability": cap,
                                        "notice": notice,
                                    },
                                )
                            )
    with workspace() as ws, out.open("w", encoding="utf-8") as f:

        def one(job: tuple) -> dict:
            t, temp, kw = job
            try:
                return {"temperature": temp} | run_one(*ws, t, llm=llm | {"temperature": temp}, **kw)
            except (RuntimeError, OSError) as e:
                return {"temperature": temp, "task": t, **kw, "error": repr(e)}

        for row in pool.map(one, jobs):
            f.write(json.dumps(row) + "\n")
            f.flush()


def main(url: str, models: str, folder: str, seeds: int = 3, workers: int = 4, limit: int = 99) -> None:
    tasks, out = list(TASKS)[: int(limit)], Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(int(workers)) as pool:
        for model in models.split(","):
            llm, name = {"url": url, "model": model}, model.replace(":", "-").replace("/", "-")
            if passes_gate(llm, tasks, pool, out / f"gate-{name}.jsonl"):
                break
        else:
            raise SystemExit("no model passed the gate")
        for part in ("resample", "kills"):
            start, path = time.time(), out / f"{part}-{name}.jsonl"
            if part == "resample":
                resample(llm, tasks, pool, path)
            else:
                kills(llm, tasks, int(seeds), pool, path)
            print(
                part,
                model,
                sum(1 for _ in path.open(encoding="utf-8")),
                "rows",
                round(time.time() - start),
                "s",
                flush=True,
            )


if __name__ == "__main__":
    main(*sys.argv[1:])
