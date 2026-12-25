"""Turn raw live rows into live.json, written next to the folder, and a short table. Written before the full live run.

Usage: python evals/analyse.py <folder with resample-*.jsonl and kills-*.jsonl>

Kill runs count only when the matching no-crash run (same task, temperature and seed) was correct.
Intervals: 95% percentile bootstrap over tasks, because runs of one task are not independent.
"""

import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

from killpoint.agent import arg_hash, canon
from killpoint.runner import DATA

GATE = 0.60
METRICS = {
    "correct": lambda r: int(r["correct"]),
    # Any effect beyond the expected ones. A repeat with a changed amount is "wrong", not "duplicate", yet still extra.
    "extra_effect": lambda r: int(r["duplicate"] + r["wrong"] > 0),
    "same_field_duplicate": lambda r: int(r["duplicate"] > 0),
    "missing": lambda r: int(r["missing"] > 0),
    "stopped_for_a_person": lambda r: int(r["outcome"] in ("escalated", "key_conflict")),
}


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def interval(by_task: dict[str, list[float]]) -> dict:
    """Pooled mean with a bootstrap over tasks."""
    tasks, rng = sorted(by_task), random.Random(0)
    values = [v for t in tasks for v in by_task[t]]
    if not values:
        return {"n": 0, "tasks": 0}
    means = []
    for _ in range(2000):
        pick = [v for t in rng.choices(tasks, k=len(tasks)) for v in by_task[t]]
        means.append(sum(pick) / len(pick))
    means.sort()
    return {
        "rate": round(sum(values) / len(values), 3),
        "low": round(means[49], 3),
        "high": round(means[1949], 3),
        "n": len(values),
        "tasks": len(tasks),
    }


def drift(rows: list[dict]) -> dict:
    """How often two independent answers to the same frozen conversation differ, and in which fields."""
    groups: dict[tuple, dict[int, dict]] = defaultdict(dict)
    errors = 0
    for r in rows:
        if "error" in r:
            errors += 1
        else:
            groups[r["task"], r["step"], r["temperature"], r["notice"]][r["sample"]] = r["call"]
    out: dict = {
        "errors": errors,
        "invalid_calls": sum(bool((r.get("call") or {}).get("invalid")) for r in rows),
    }
    for temp in (0.0, 0.7):
        for notice in (False, True):
            changed, stopped, structured, free = (defaultdict(list) for _ in range(4))
            for (task, step, t, n), after in groups.items():
                if (t, n) != (temp, notice):
                    continue
                before = groups.get((task, step, temp, False), {})
                # The first decision never sees the notice. Pairs use different samples, so no answer meets itself.
                for i in range(0, 10, 2):
                    a, b = before.get(i, "gone"), after.get(i + 1, "gone")
                    if a in ("gone", None) or b == "gone" or a.get("invalid"):
                        continue
                    stopped[task].append(b is None)
                    if b is None or b.get("invalid"):
                        continue
                    changed[task].append(arg_hash(a["tool"], a["args"]) != arg_hash(b["tool"], b["args"]))
                    if a["tool"] != b["tool"] or a["tool"] not in DATA["tools"]:
                        continue
                    text = set(DATA["tools"][a["tool"]]["free_text"])
                    for k in set(a["args"]) | set(b["args"]):
                        (free if k in text else structured)[task].append(
                            canon(a["args"].get(k)) != canon(b["args"].get(k))
                        )
            out[f"temperature {temp}, notice {notice}"] = {
                "call_changed": interval(changed),
                "model_stopped": interval(stopped),
                "structured_field_changed": interval(structured),
                "free_text_field_changed": interval(free),
            }
    return out


def killed_call(r: dict) -> str:
    """Splits chosen after seeing the results, so read them as a description and not as a test."""
    if r["task"].startswith("OWN-REPEAT"):
        return "same call needed twice"
    # Kills are after the action, so the ledger holds the killed call at that position.
    tool = DATA["tools"][r["effects"][r["kill_step"]]["tool"]]
    return f"{'has free text' if tool['free_text'] else 'structured only'}, repeat {tool['repeat']}"


def kills(rows: list[dict]) -> dict:
    ok = {
        (r["task"], r["temperature"], r["seed"]): r["correct"]
        for r in rows
        if r["kill"] == "none" and "error" not in r
    }
    out: dict = {
        "errors": sum("error" in r for r in rows),
        "never_reached_kill_point": 0,
        "gate": {},
        "arms": {},
        "arms_by_killed_call": {},
        "saved_minus_regenerated": {},
    }
    for temp in (0.0, 0.7):
        base = defaultdict(list)
        for (t, tt, _), good in ok.items():
            if tt == temp:
                base[t].append(good)
        out["gate"][str(temp)] = interval(base) | {
            "passed": bool(base) and sum(map(sum, base.values())) >= GATE * sum(map(len, base.values()))
        }
        arms: dict[tuple, dict[tuple, dict]] = defaultdict(dict)
        for r in rows:
            if (
                r["kill"] == "none"
                or "error" in r
                or r["temperature"] != temp
                or not ok.get((r["task"], temp, r["seed"]))
            ):
                continue
            if r["killed"]:
                arms[r["guard"], r["saved"], r["notice"]][r["task"], r["seed"]] = r
            else:
                out["never_reached_kill_point"] += 1
        for (guard, saved, notice), cell in sorted(arms.items()):
            res = {}
            for name, metric in METRICS.items():
                by = defaultdict(list)
                for (t, _), r in cell.items():
                    by[t].append(metric(r))
                res[name] = interval(by)
            label = f"{temp} | {guard} | {'saved' if saved else 'regenerated'}{' + notice' if notice else ''}"
            out["arms"][label] = res
            split: dict[str, Counter] = defaultdict(Counter)
            for r in cell.values():
                split[killed_call(r)].update(
                    {"runs": 1} | {name: metric(r) for name, metric in METRICS.items()}
                )
            out["arms_by_killed_call"][label] = {k: dict(v) for k, v in sorted(split.items())}
        for guard in ("none", "arg_hash", "step_id", "reconcile"):
            for notice in (False, True):
                a, b = arms[guard, True, False], arms[guard, False, notice]
                for name in ("correct", "extra_effect"):
                    by = defaultdict(list)
                    for k in sorted(a.keys() & b.keys()):
                        by[k[0]].append(METRICS[name](a[k]) - METRICS[name](b[k]))
                    label = f"{temp} | {guard}{' + notice' if notice else ''} | {name}"
                    out["saved_minus_regenerated"][label] = interval(by)
    return out


def main(folder: Path) -> None:
    result = {}
    for path in sorted(folder.glob("kills-*.jsonl")):
        model = path.stem.removeprefix("kills-")
        result[model] = {"drift": drift(read(folder / f"resample-{model}.jsonl")), "kills": kills(read(path))}
    (folder.parent / "live.json").write_text(json.dumps(result, indent=1) + "\n", "utf-8", newline="\n")

    def show(m: dict) -> str:
        if not m["n"]:
            return "-"
        # When every run gave the same answer the bootstrap has no spread, and [x, x] would look like certainty.
        spread = f"[{m['low']:.2f}, {m['high']:.2f}]" if m["low"] != m["high"] else "[no spread]"
        return f"{m['rate']:.3f} {spread} n={m['n']}/{m['tasks']} tasks"

    for model, r in result.items():
        print(f"\n## {model}\nerrors {r['drift']['errors']} {r['kills']['errors']}")
        for k, v in r["drift"].items():
            if isinstance(v, dict):
                print(k, "\n   ", "\n    ".join(f"{m:26}{show(x)}" for m, x in v.items()))
        print("gate", {k: (show(v), v["passed"]) for k, v in r["kills"]["gate"].items()})
        for k, v in r["kills"]["arms"].items():
            print(f"{k:38}", " ".join(f"{m} {x['rate']:.2f}" for m, x in v.items()), f"n={v['correct']['n']}")
        print("not reached:", r["kills"]["never_reached_kill_point"], "\nsaved minus regenerated:")
        for k, v in r["kills"]["saved_minus_regenerated"].items():
            print(f"  {k:42}{show(v)}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
