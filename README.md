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

If the decision was not saved, the restarted agent asks the model again, and the model may answer differently.
Qwen2.5 7B ran on a free Kaggle T4: 25 tasks, 3 seeds, 1,800 real kills, no errors. It got every task right without a crash.
Kills are after the action and before the checkpoint. Each guard gets the tool support it needs. 75 runs per cell.

**Runs with an extra effect** (a duplicate, or a repeat with changed values), then **runs stopped for a person**:

| Guard | Saved decision | Asked again, temp 0 | Asked again, temp 0.7 | Asked again + restart notice, temp 0 / 0.7 |
|---|---|---|---|---|
| None | 100% | 100% | 100% | 100% / 100% |
| Key from a hash of the arguments | **0%** | 0% | **16%** | 20% / 23% |
| Key from the step number | 0% | 0%, 1% stopped | 0%, 16% stopped | 3%, 15% stopped / 1%, 23% stopped |
| Reconcile by reading back | 0% at temp 0, 1% at 0.7 | 0% | 3% | 5% / 5% |

- **Reworded text defeats the argument hash.** At temperature 0.7, tasks with a free-text field repeated the action in 12 of
  21 runs. Tasks with only structured fields did so in 0 of 48. This split was chosen after seeing the data.
- **Saving the decision before acting fixes it.** With an argument hash at 0.7, saved minus asked again is -16 points
  (95% interval -29 to -4, bootstrap over tasks).
- **Telling the model about the restart made things worse.** At temperature 0 the call changed in 1% of paired samples without
  the notice and in 18% with it. Only one wording was tested.
- **A step-number key turns most duplicates into stops.** The service refuses a reused key with new content, so the agent is stuck, not wrong.
- **An argument hash still loses work** when a task needs the same call twice: all 6 such runs per arm, saved or not.

Where saving made no clear difference: at temperature 0 without the notice, and with read-back (the intervals include zero).
The one extra effect in the saved read-back arm was not a missed crash duplicate: the guard caught that, then the model
repeated a finished step by itself.

One live run (`RB-CLOUD-003`, temperature 0, read-back, with the notice). The task was to remove 3 instances:

| Ledger | |
|---|---|
| drain_and_terminate worker-fleet, 3 | before the crash |
| drain_and_terminate worker-fleet, **2** | after the restart, so read-back found no match |
| drain_and_terminate worker-fleet, **1** | 6 instances gone in total |

Four other models failed the no-crash gate of 60% and were not used: Llama 3.1 8B (44%), Hermes 3 8B (36%), Mistral Nemo 12B
(32%) and Granite 3.3 8B (0%). A second round with larger models is running, so for now this is a **one-model result**.
All intervals are in [live.json](results/live.json), and the raw rows are in [results/live](results/live). CI recomputes one from the other.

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
