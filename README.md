# killpoint

An AI agent sends a payment, then its process dies before it can write down that the payment was sent.
It restarts. Does the customer pay twice?

killpoint is a test harness for that moment. It runs a tool-using agent as a separate process, really kills it
(SIGKILL on Linux, TerminateProcess on Windows) at a chosen point, restarts it, and checks an effect ledger that
outlived the crash.

```
decide -> [save decision] -> (before_act) -> act -> (after_act) -> checkpoint -> (after_checkpoint)
                                                        ^ the dangerous window
```

## One failure, traced

Task: "Transfer $30 from Alice's account to Bob's account." The agent is killed right after the deduction, before the
checkpoint. Both ledgers come from real runs of this repo.

| No guard | Saved decision + read-back |
|---|---|
| deduct acc_alice 30 | deduct acc_alice 30 |
| **deduct acc_alice 30** | credit acc_bob 30 |
| credit acc_bob 30 | |
| Alice paid twice | Correct |

## Result 1: scripted decisions

1,812 runs with 1,512 real kills over 25 tasks. Decisions are fixed, so every failure comes from the guard and not from a model.
The table shows kills in the dangerous window (`after_act`), 42 kill targets per cell.

| Guard | Tool accepts a key | Tool can be queried | Tool offers neither |
|---|---|---|---|
| None | 42 duplicated | 42 duplicated | 42 duplicated |
| Key from a hash of the arguments | 38 correct, **4 lost** | 42 duplicated | 42 duplicated |
| Key from the step number | 42 correct | 42 duplicated | 42 duplicated |
| Saved decision, then reconcile | 42 correct | 42 correct | 42 stopped for a person |

- A key protects nothing when the tool ignores it.
- An argument hash loses work when a task needs the same call twice ("two refunds of $25"). It does so even without a crash.
- When a tool accepts no key and cannot be queried, no guard here can know what happened. The honest result is to stop and ask.
  This also stops runs where the action had not happened yet (42 of 42 `before_act` kills).

CI repeats all runs on Linux and fails if any count changes.

## Result 2: a live model decides again

Pending: the full run is queued on a free Kaggle T4. No live numbers are claimed until it finishes.

## Run it

```
uv sync
uv run pytest
uv run python evals/scripted.py          # about 3.5 minutes on an 8-core laptop
uv run python evals/live.py http://localhost:11434/v1 qwen2.5:7b-instruct out   # any OpenAI-compatible server
uv run python evals/analyse.py out
```

## How it works

| File | Job |
|---|---|
| [service.py](src/killpoint/service.py) | Tool service with an SQLite ledger, in its own process so it survives the agent |
| [agent.py](src/killpoint/agent.py) | The loop, the guards, the state file and the kill points |
| [runner.py](src/killpoint/runner.py) | Starts, kills, restarts and grades |
| [tasks.json](src/killpoint/tasks.json) | 25 tasks with expected calls, built by [build_tasks.py](evals/build_tasks.py) |

The runner kills only after the agent reports that it is blocked at the kill point, so timing is not random.
[DESIGN.md](DESIGN.md) holds the rules that were set before the results, and every later change.

## What this does not show

- The tools are simulated. No real payment, mail or cloud service was tested.
- Kills hit the agent process only. The tool service, disk and network do not fail here.
- One agent, one call at a time, short tasks (one or two calls).
- The service commits an effect before it replies and can be queried at once. A real one may lag, and read-back would then miss effects.
- Nothing here is "exactly once". It shows which guard fails in which tested case.

## Related work

Crash testing of agents is not new, and this repo does not claim to be first. See arXiv 2611.23353, 2608.03836, 2603.20625
(ACRFence), 2611.31554 and 2609.29095 (Limbo), and [UndoBench](https://github.com/tradertanmay/undobench). DESIGN.md states what differs.

23 task objectives and all tool schemas are adapted from UndoBench (data CC BY 4.0), commit 4a25c4f. Details were added where an objective left an
argument open. Expected calls, the service and the grading are this repo's own.
