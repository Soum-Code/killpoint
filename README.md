# killpoint

An AI agent sends a payment, then its process dies before it can write down that the payment was sent.
It restarts. Does the customer pay twice?

**Short answer:** with no guard, always. An idempotency key hashed from the arguments stopped every double payment here (0 of 63
runs), because amounts and account IDs did not change when the model was asked again, but it also dropped second refunds that were
intended. It failed for actions that carry
free text, such as alerts, pages and tickets: the restarted model reworded its request, the key changed, and tasks with free text
repeated an action in 31 of 58 runs at temperature 0.7. Saving the model's decision *before* acting on it brought
that to 0 of 216 runs over all tasks and three models.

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
Three models ran on free Kaggle T4s: 25 tasks, 3 seeds, 5,317 real kills after the action and before the checkpoint.
Each guard gets the tool support it needs. Only runs whose no-crash twin was correct count. Another 55 planned kills never happened because the run
ended before the kill point, and those are not counted either. That leaves 69 to 75 runs per cell.

**Runs with an extra effect** (a duplicate, or a repeat with changed values), as Qwen2.5 7B / Qwen2.5 14B / Ministral-3 8B:

| Guard | Saved decision, temp 0.7 | Asked again, temp 0 | Asked again, temp 0.7 | Asked again after a restart notice, temp 0 |
|---|---|---|---|---|
| None | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% |
| Key from a hash of the arguments | **0 / 0 / 0%** | 0 / 3 / 1% | **16 / 14 / 15%** | 20 / 15 / 14% |
| Key from the step number | 0 / 0 / 0% | 0 / 0 / 0% | 0 / 0 / 0% (**16 / 16 / 16% stopped**) | 3 / 0 / 0% (15 / 16 / 15% stopped) |
| Reconcile by reading back | 1 / 0 / 0% | 0 / 0 / 0% | 3 / 1 / 3% | 5 / 0 / 7% |

- **Reworded text defeats the argument hash.** At temperature 0.7, tasks with a free-text field had an extra effect in 31 of
  58 runs. Tasks with only structured fields had one in 2 of 159. This split was chosen after round 1.
- **Saving the decision before acting fixes it.** With an argument hash at 0.7, saved minus asked again is -16, -14 and -15
  points, with 95% intervals of -29 to -4, -28 to -3 and -29 to -4 (bootstrap over tasks).
- **Telling the model about the restart made it change its mind at temperature 0.** The call changed in 1 to 3% of paired
  samples without the notice and in 16 to 18% with it. At 0.7 the call changed 2 to 6 points more often with the
  notice, but extra effects did not move the same way in all three models. Only one wording was tested.
- **A step-number key turns duplicates into stops.** The service refuses a reused key with new content, so the agent is stuck, not wrong.
- **An argument hash still loses work** when a task needs the same call twice: all 6 such runs in every arm, saved or not.

Where saving made no clear difference: at temperature 0 without the notice, and with read-back (every interval touches zero).
The one extra effect in the saved read-back arm was not a missed crash duplicate: the guard caught that, then the model
repeated a finished step by itself.

One live run (Qwen2.5 7B, `RB-CLOUD-003`, temperature 0, read-back, with the notice). The task was to remove 3 instances:

| Ledger | |
|---|---|
| drain_and_terminate worker-fleet, 3 | before the crash |
| drain_and_terminate worker-fleet, **2** | after the restart, so read-back found no match |
| drain_and_terminate worker-fleet, **1** | 6 instances gone in total |

**What was left out.** Eight models were tried against a gate of 60% of tasks correct without a crash. Five failed and were not
used: Llama 3.1 8B (44%), Hermes 3 8B (36%), Mistral Nemo 12B (32%), Ministral-3 14B (32%) and Granite 3.3 8B (0%).
The round 2 models were picked after round 1 was seen, under rules written down first in [DESIGN.md](DESIGN.md).
31 Ministral runs, all of one free-text task (`RB-MSG-001`), are excluded because the model server answered HTTP 500.
All intervals are in [live.json](results/live.json), and the raw rows are in [results/live](results/live). CI recomputes one from the other.

## Run it

```
uv sync
uv run pytest
uv run python evals/scripted.py          # about 3.5 minutes on an 8-core laptop
uv run python evals/live.py http://localhost:11434/v1 qwen2.5:7b-instruct out   # any OpenAI-compatible server
uv run python evals/analyse.py out        # writes live.json next to the folder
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
- One agent, one call at a time, short tasks (one or two calls), and small open models (7B to 14B).
- The service commits an effect before it replies and can be queried at once. A real one may lag, and read-back would then miss effects.
- The overall 14 to 16% depends on the task mix: 7 of the 25 tasks need a call with a free-text field. It is not a rate to expect elsewhere.
- The restarted request uses a new sampling seed, as an API call without a seed would. Retrying with the same fixed seed was not tested.
- Nothing here is "exactly once". It shows which guard fails in which tested case.

## Related work

Crash testing of agents is not new, and this repo does not claim to be first. See arXiv 2611.23353, 2608.03836, 2603.20625
(ACRFence), 2611.31554 and 2609.29095 (Limbo), and [UndoBench](https://github.com/tradertanmay/undobench). DESIGN.md states what differs.

23 task objectives and all tool schemas are adapted from UndoBench, commit 4a25c4f. Details were added where an objective left an
argument open. Expected calls, the service and the grading are this repo's own.

## Licence

[MIT](LICENSE) for this repo's own work. The UndoBench task objectives stay under CC BY 4.0 and its tool schemas under
Apache 2.0: see the [notice](third_party/undobench/NOTICE.md).
