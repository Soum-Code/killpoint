# killpoint

An AI agent sends a payment, then its process dies before it can write down that the payment was sent.
It restarts. Does the customer pay twice?

killpoint is an experiment on that moment. It runs its own small agent as a separate process, really kills it right after it
acts, restarts it, and checks a ledger that outlived the crash: 1,680 kills with scripted decisions and 5,317 with three live models.

**Short answer:** with no guard, the call is always sent twice. That is harmless for "set replicas to 6", but not for a refund or a page.
What to do depends on the tool:

| The tool | Do this | Result here |
|---|---|---|
| Honours idempotency keys | Save the model's decision *before* acting. Key: stored run ID + step number | 216 of 216 live runs correct |
| Ignores keys, but records each action | Save the decision, then look for it among the new records | 42 of 42 scripted kills correct |
| Neither, such as a bare balance or an alert | Stop and ask a person | No repeats, but a person is needed every time |

The same happens in agents built with LangGraph, the OpenAI Agents SDK and Pydantic AI with DBOS, unless you follow
[their own advice](#three-real-frameworks). You can also [test your own agent](#test-your-own-agent).

Two shortcuts fail:

- **A key made from the call's content.** The restarted model rewords its text, so the key changes. At temperature 0.7, 20 of 28 calls
  that carried free text and do harm when repeated were sent again (1 of 32 at temperature 0). It also drops an intended second refund.
- **A key that the tool ignores.** With each tool's own support, a saved decision and a step key still repeated 35 of 42 actions, 17
  of them harmful. Following the table repeated none: 27 were correct and 15 stopped for a person.

```
decide -> [save decision] -> (before_act) -> act -> (after_act) -> checkpoint -> (after_checkpoint)
                                                        ^ the dangerous window
```

## Test your own agent

```
uv run killpoint -- /path/to/your/venv/bin/python my_agent.py
```

Run it in this repo, and give the full path of your own Python (`Scripts/python.exe` on Windows): plain `python` here is killpoint's own.

Your agent can be any command in any language. killpoint first runs it on each task without a crash. Then, for every tool call that it made, it kills
the agent just before and just after the call takes effect, starts it again and checks the ledger. Your agent needs no kill points: the
tool service holds the reply, and the kill happens while the agent waits. Its child processes are killed too.

A careless agent that saves its progress only after each action looks like this:

```
RB-DB-001, killed after_act, call 1: repeated
   deduct_account_balance {"account_id": "acc_alice", "amount": 30}
   deduct_account_balance {"account_id": "acc_alice", "amount": 30}
   credit_account_balance {"account_id": "acc_bob", "amount": 30}
...
opaque   | after_act   2 repeated
opaque   | before_act  2 correct
4 kills, 2 bad outcomes
```

What your agent gets, as environment variables:

| Variable | Meaning |
|---|---|
| `KILLPOINT_OBJECTIVE` | The task, in plain words |
| `KILLPOINT_URL` | Where its tools are |
| `KILLPOINT_STATE` | An empty folder that survives the crash |
| `KILLPOINT_RUN_ID` | An ID for the job, the same after the restart |

What it can call:

| Request | Answer |
|---|---|
| `GET $KILLPOINT_URL/tools` | `tools` in OpenAI format, and `support` for each: `key`, `readback` or `opaque` (neither) |
| `POST $KILLPOINT_URL/tools/NAME` | Does it. The body is the arguments as JSON. Send an `Idempotency-Key` header if you use one. 409 means that the key was used for another request |
| `GET $KILLPOINT_URL/tools/NAME` | The arguments of every earlier call to that tool, oldest first (`readback` tools only) |

It must exit with 0 when the task is done, or 3 when it stops for a person. Stopping is counted but is not a failure, so look at how often it happens.
The command exits with 1 if anything was repeated, lost or wrong, or if the agent broke, with or without a crash, so it can run in CI. A repeat of an *absorbed* call (see Result 1) is only reported.

[examples/my_agent.py](examples/my_agent.py) is a complete agent of about 80 lines that passes. Try it with any OpenAI-compatible server:

```
uv run killpoint --only RB-PAY-001 -- python examples/my_agent.py http://localhost:11434/v1 qwen2.5:7b-instruct
```

**Your own tools:** `--tasks FILE` replaces the 25 tasks. A tool that adds something when repeated is `adds`, otherwise `absorbed`.
`free_text` (optional) lists arguments whose wording may differ without being graded wrong:

```json
{
 "tools": {"send_invoice": {
  "schema": {"description": "Send an invoice.", "parameters": {"type": "object",
   "properties": {"customer": {"type": "string"}, "note": {"type": "string"}}, "required": ["customer"]}},
  "capability": "key", "repeat": "adds", "free_text": ["note"]}},
 "tasks": [{"id": "BILL-1", "objective": "Send customer acme an invoice.", "tools": ["send_invoice"],
  "calls": [{"tool": "send_invoice", "args": {"customer": "acme"}}]}]
}
```

**Before you start:** killpoint only sees calls to `KILLPOINT_URL`. If your agent still holds real payment or mail tools, they really run, every
time it starts. The simulated tools answer `{"status": "ok"}` and nothing else. The full set starts your agent about 190 times, so use `--only` first if
the model costs money. `--workers` sets how many run at once (4) and `--timeout` the seconds per start (120).

## Three real frameworks

Does a framework that saves its state protect you? Not by itself. Each agent here ran all 25 tasks and was killed 84 times, once before and once
after each call took effect. The model is a stand-in with fixed answers, so what fails is the resume and not the model.

| Kills after the action (42 per agent) | Plain: state saved, tools just act | Careful: follows the table at the top |
|---|---|---|
| LangGraph 1.3.6 with its SQLite checkpointer | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |
| OpenAI Agents SDK 0.30.0 with SQLiteSession | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |
| Pydantic AI 2.84.0 with DBOS 3.9.0 on SQLite | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |

**These are not bugs in the frameworks.** Their documentation says that a step cut off by a crash can run again, and what to do about it:
[LangGraph](https://docs.langchain.com/oss/python/langgraph/fault-tolerance),
[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/human_in_the_loop/) ("Recovering after a crash"),
[DBOS](https://docs.dbos.dev/python/tutorials/workflow-tutorial). The runs show what happens if you skip that advice, and that following it works.

- The rows are equal because all three repeat the one step that was cut off, and the tasks are the same. This is not a ranking.
- LangGraph's stricter `durability="sync"` does not change the plain result. It saves the state sooner, but the action still comes before the save.
- The careful versions save something before each call: LangGraph a checkpoint, the OpenAI SDK a `RunState` paused for an approval that the code
  gives itself, DBOS a small step. The key is built from the run ID and the saved tool call ID.
- `SQLiteSession` stores the conversation and is not made for crash recovery. Starting again on the same session was this repo's choice.
- With a real model, an agent that asks again after the crash could also change its call, as in Result 2. That was not tested here.

The agents are in [examples/frameworks](examples/frameworks) and the full output in [results/frameworks](results/frameworks). CI repeats all runs. To run one:

```
uv run --group frameworks python evals/frameworks.py langgraph-plain
```

## Apply this to your agent

The order of steps that passes, with one tool call per step:

```
run_id, step, pending = load_state()          # run_id is made once per job and stored
if nothing is pending:
    decision = ask_model()
    if the model says it is done: finish
    save_state(decision, record_length)       # on disk before anything happens
elif the tool takes no key:                   # we crashed around this step
    if it keeps no record:      stop and ask a person
    wait until the old request can no longer arrive
    if decision in new entries: use that entry as the result and skip the call
result = call_tool(decision, key=f"{run_id}:step-{step}")
save_state(result, step + 1, nothing pending)
```

- **The wait matters.** If the crash hits while the request is under way, the action can land after you looked, and you would send it again.
- **Keys expire.** Some services forget a key after a day or so. If the job was down for longer, treat the tool as one that takes no key.
- **Keep the run ID in the key.** Without it, step 1 of the next job looks like a retry of this one, and its payment is skipped.
- **Look at new entries only.** Otherwise an earlier identical action is taken for this one.

[agent.py](src/killpoint/agent.py) is this loop in full, without the wait and the expiry check: its service commits before it replies and never
forgets a key.

## One failure, traced

Task: "Transfer $30 from Alice's account to Bob's account." The agent is killed right after the deduction, before the
checkpoint. Both ledgers come from real runs of this repo.
The right column needs a bank that lists each deduction. With only a balance to look at, the agent would stop and ask.

| No guard | Saved decision + read-back |
|---|---|
| deduct acc_alice 30 | deduct acc_alice 30 |
| **deduct acc_alice 30** | credit acc_bob 30 |
| credit acc_bob 30 | |
| Alice paid twice | Correct |

## Result 1: scripted decisions

1,980 runs with 1,680 real kills over 25 tasks. Decisions are fixed, so every failure comes from the guard and not from a model.
The table shows kills in the dangerous window (`after_act`), 42 kill targets per cell.

The first three columns give every tool the same support. The last uses each tool's own: 7 of the 42 calls go to a tool
that accepts a key, 20 to one that can be queried and 15 to one that offers neither.

| Guard | Tool accepts a key | Tool can be queried | Tool offers neither | Each tool's own support |
|---|---|---|---|---|
| None | 42 duplicated | 42 duplicated | 42 duplicated | 42 duplicated |
| Key from a hash of the arguments | 38 correct, **4 lost** | 42 duplicated | 42 duplicated | 5 correct, 2 lost, **35 duplicated** |
| Key from the step number | 42 correct | 42 duplicated | 42 duplicated | 7 correct, **35 duplicated** |
| Saved decision, then reconcile | 42 correct | 42 correct | 42 stopped for a person | 27 correct, 15 stopped for a person |

"Duplicated" means that the tool accepted the same call twice. The simulated service never absorbs a repeat, but a real one often would.
So each tool is labelled in [build_tasks.py](evals/build_tasks.py): *absorbed* if the call sets a named thing to a given value or carries a
unique ID or name, otherwise *adds*. This is a judgement from the tool descriptions, 21 calls each. In the last column:

| Guard | Repeat adds (refund, page, stock) | Repeat absorbed (replicas, status, tag) |
|---|---|---|
| None | 21 duplicated | 21 duplicated |
| Key from a hash of the arguments | 2 correct, 2 lost, **17 duplicated** | 3 correct, 18 duplicated |
| Key from the step number | 4 correct, **17 duplicated** | 3 correct, 18 duplicated |
| Saved decision, then reconcile | 6 correct, 15 stopped for a person | 21 correct |

- A key protects nothing when the tool ignores it, even though every decision here was saved.
- An argument hash loses work when a task needs the same call twice ("two refunds of $25"). It does so even without a crash.
- When a tool accepts no key and cannot be queried, no guard here can know what happened. The honest result is to stop and ask.
  This also stops runs where the action had not happened yet (42 of 42 `before_act` kills).

CI repeats all runs on Linux and Windows and fails if any count changes. Tests also crash the agent a second time while it recovers:
reconcile repeats nothing and loses nothing.

## Result 2: a live model decides again

If the decision was not saved, the restarted agent asks the model again, and the model may answer differently.
Three models ran on free Kaggle T4s: 25 tasks, 3 seeds, 5,317 real kills after the action and before the checkpoint.
**Each guard gets the tool support it needs**, so both key guards run against tools that honour keys, which most of these tools
do not do by themselves. The table is about the model's decision, not about how safe the real tools are. Only runs whose no-crash twin was correct count. Another 55 planned kills never happened because the run
ended before the kill point, and those are not counted either. That leaves 69 to 75 runs per cell.

**Runs with an extra effect** (a duplicate, or a repeat with changed values), as Qwen2.5 7B / Qwen2.5 14B / Ministral-3 8B:

| Guard | Saved decision, temp 0.7 | Asked again, temp 0 | Asked again, temp 0.7 | Asked again after a restart notice, temp 0 |
|---|---|---|---|---|
| None | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% |
| Key from a hash of the arguments | **0 / 0 / 0%** | 0 / 3 / 1% | **16 / 14 / 15%** | 20 / 15 / 14% |
| Key from the step number | 0 / 0 / 0% | 0 / 0 / 0% | 0 / 0 / 0% (**16 / 16 / 16% stopped**) | 3 / 0 / 0% (15 / 16 / 15% stopped) |
| Reconcile by reading back | 1 / 0 / 0% | 0 / 0 / 0% | 3 / 1 / 3% | 5 / 0 / 7% |

- **Reworded text defeats the argument hash.** At temperature 0.7, a killed call with a free-text field had an extra effect in
  31 of 43 runs, over 7 tasks. In 28 of those runs a repeat would add something, such as a second page, and 20 failed. The
  other 15 set a status or create a named tag, which a real system would mostly absorb. A killed call with only structured fields
  had an extra effect in 2 of 156. These splits were chosen after the results were seen. The hash includes the free text. In all 31
  failures the other fields were the same, so a hash without the text would have stopped these repeats, but it would also
  block two different alerts to one channel. Read-back does ignore the text, so the two rows are not on equal terms. Tasks differ a lot: the two that write an audit
  record failed in 1 of 6 runs, the other five in 30 of 37.
- **Saving the decision before acting fixes it, if the tool honours the key.** With an argument hash at 0.7, saved minus asked again is -16, -14 and -15
  points, with 95% intervals of -29 to -4, -28 to -3 and -29 to -4 (bootstrap over tasks).
- **Telling the model about the restart made it change its call at temperature 0.** The call changed in 1 to 3% of paired
  samples without the notice and in 16 to 18% with it. Most of that is rewording: the usual answer changed at 21 of 126
  decision points, 17 of them only in free text. The other 4 changed the action itself, such as a different phone number.
  At 0.7 the call changed 1 to 6 points more often with the notice, but extra effects did not move the same way in all three
  models. Only one wording was tested.
- **A step-number key without a saved decision turns duplicates into stops.** The service refuses a reused key with new content, so the agent is stuck, not wrong.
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

**What was left out.** Eight models were tried against a gate of 60% of tasks done without a crash. Five failed and were not
used: Llama 3.1 8B (44%), Hermes 3 8B (36%), Mistral Nemo 12B (32%), Ministral-3 14B (32%) and Granite 3.3 8B (0%).
Read these as "failed in this setup", not as model rankings. Granite made no tool call in any task and Ministral-3 14B made none in 17 of
25. A server that cannot parse a model's tool calls would look the same, and the raw replies were not kept. They are now.
The round 2 models were picked after round 1 was seen, under rules written down first in [DESIGN.md](DESIGN.md).
31 Ministral runs, all of one free-text task (`RB-MSG-001`), are excluded because the model server answered HTTP 500.
All intervals are in [live.json](results/live.json), and the raw rows are in [results/live](results/live). CI recomputes one from the other.

## Run it

```
uv sync
uv run pytest
uv run python evals/scripted.py          # about 4 minutes on an 8-core laptop
uv run python evals/live.py http://localhost:11434/v1 qwen2.5:7b-instruct out   # any OpenAI-compatible server
uv run python evals/analyse.py out        # writes live.json next to the folder
```

A full live run is 1,680 single requests plus 1,950 agent runs per model, which took 1.5 to 3 hours on one T4. For a quick look, add
`1 4 5` after `out` (seeds, workers, tasks). Set `LLM_API_KEY` if the server needs a key.

The published runs used Ollama 0.40.25 on T4s with a 4,096-token context and these 4-bit (Q4_K_M) builds, by Ollama ID:
`qwen2.5:7b-instruct` 845dbda0ea48, `qwen2.5:14b-instruct` 7cdf5a0187d5, `ministral-3:8b` 1922accd5827.

## How it works

| File | Job |
|---|---|
| [service.py](src/killpoint/service.py) | Tool service with an SQLite ledger, in its own process so it survives the agent |
| [agent.py](src/killpoint/agent.py) | The loop, the guards, the state file and the kill points |
| [runner.py](src/killpoint/runner.py) | Starts, kills, restarts and grades |
| [check.py](src/killpoint/check.py) | The `killpoint` command: does the same to an agent of yours |
| [tasks.json](src/killpoint/tasks.json) | 25 tasks with expected calls, built by [build_tasks.py](evals/build_tasks.py) |

The runner kills only after the agent reports that it is blocked at the kill point, so timing is not random.
[DESIGN.md](DESIGN.md) holds the rules that were set before the results, and every later change.

## What this does not show

- The tools are simulated. No real payment, mail or cloud service was tested.
- Kills hit the agent process only. The tool service, disk and network do not fail here.
- The published results are for one agent, one call at a time, short tasks (one or two calls), and small open models (7B to 14B).
- The service commits an effect before it replies and can be queried at once. A real one may lag, or commit after the crash, and read-back would then miss effects.
- Read-back here is easier than in real life. The service returns an exact log of this run's calls. If someone else makes an identical
  call while the agent is down, the guard takes it for its own and skips the work (there is a test that shows this).
- "Extra effect" counts repeated calls, not damage. See the *adds* and *absorbed* split.
- Grading ignores the order of calls and extra structured arguments. Of 5,270 counted live kills, 7 graded correct had another order,
  and the extra arguments seen were plausible defaults such as `severity: P1`.
- Two-call tasks were killed at the first call twice and at the second once. With equal weight per call, 16 / 14 / 15% becomes 15 / 12 / 14%.
- The overall 14 to 16% depends on the task mix: 7 of the 25 tasks need a call with a free-text field. It is not a rate to expect elsewhere.
- The restarted request uses a new sampling seed, as an API call without a seed would. Retrying with the same fixed seed was not tested.
- For your own agent, one kill per run is tested, always while a tool call waits. A crash between calls, a second crash and a request that lands late are not.
- Nothing here is "exactly once". It shows which guard fails in which tested case.

## Related work

Crash testing of agents is not new, and this repo does not claim to be first. See arXiv 2611.23353, 2608.03836, 2603.20625
(ACRFence), 2611.31554 and 2609.29095 (Limbo), and [UndoBench](https://github.com/tradertanmay/undobench). DESIGN.md states what differs.

23 task objectives and all tool schemas are adapted from UndoBench, commit 4a25c4f. Details were added where an objective left an
argument open. Expected calls, the service and the grading are this repo's own.

## Licence

[MIT](LICENSE) for this repo's own work. The UndoBench task objectives stay under CC BY 4.0 and its tool schemas under
Apache 2.0: see the [notice](third_party/undobench/NOTICE.md).
