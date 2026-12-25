"""Scripted matrix: fixed decisions, so every failure here comes from the guard, not from a model.

Usage: python evals/scripted.py [workers]
"""

import itertools
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from killpoint.runner import DATA, GUARDS, KILLS, TASKS, run_one, workspace

OUT = Path(__file__).parents[1] / "results" / "scripted.json"


def label(r: dict) -> str:
    if r["duplicate"]:
        return "duplicate"
    return "escalated" if r["outcome"] == "escalated" else "correct" if r["correct"] else "missing_or_wrong"


def main(workers: int) -> None:
    jobs = [
        (t, g, k, s, c)
        for t, g, k, c in itertools.product(TASKS, GUARDS, KILLS, ("key", "readback", "opaque", "native"))
        for s in range(len(TASKS[t]["calls"]) if k != "none" else 1)
        if c != "native" or k == "after_act"  # each tool's own support matters only in the dangerous window
    ]
    with workspace() as ws, ThreadPoolExecutor(workers) as pool:
        rows = list(
            pool.map(
                lambda j: run_one(
                    *ws, j[0], saved=True, guard=j[1], kill=j[2], kill_step=j[3], capability=j[4]
                ),
                jobs,
            )
        )
    assert all(r["killed"] == (r["kill"] != "none") for r in rows), "a planned kill did not happen"
    table: dict[str, Counter] = {}
    for r in rows:
        table.setdefault(f"{r['guard']} | {r['capability']} | {r['kill']}", Counter())[label(r)] += 1
    # The same runs with each tool's own support, split by whether a real system would absorb the repeat.
    split: dict[str, Counter] = {}
    for r in rows:
        if r["capability"] == "native":
            tool = TASKS[r["task"]]["calls"][r["kill_step"]]["tool"]
            split.setdefault(f"{r['guard']} | repeat {DATA['tools'][tool]['repeat']}", Counter())[
                label(r)
            ] += 1
    naive = [r for r in rows if r["guard"] == "none" and r["kill"] == "after_act"]
    assert all(r["duplicate"] for r in naive), "the harness is wrong: no guard must duplicate at after_act"
    failures = [
        {k: r[k] for k in ("task", "guard", "capability", "kill", "kill_step")} | {"label": label(r)}
        for r in rows
        if r["guard"] != "none" and label(r) not in ("correct", "escalated")
    ]
    OUT.write_text(
        json.dumps(
            {"runs": len(rows), "table": table, "native_by_repeat": split, "guard_failures": failures},
            indent=1,
        )
        + "\n",
        "utf-8",
        newline="\n",
    )
    print(len(rows), "runs,", sum(r["killed"] for r in rows), "kills")
    for k, v in (table | split).items():
        print(f"{k:42}", dict(v))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
