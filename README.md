# killpoint

[![ci](https://github.com/Soum-Code/killpoint/actions/workflows/ci.yml/badge.svg)](https://github.com/Soum-Code/killpoint/actions/workflows/ci.yml)

**An AI agent sends a payment, then crashes before it writes that down. It restarts. Does the customer pay twice?**

killpoint finds out. It runs an agent, really kills its process around every tool call, restarts it, and compares what the agent did with what
it should have done. It works on any agent that you can start from a command line, in any language.

## What it found

**Saving the agent's state is not enough.** Agents built with three popular frameworks, state saving on, 42 kills each right after an action:

| Framework | Written the plain way | With the fix below |
|---|---|---|
| LangGraph | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |
| OpenAI Agents SDK | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |
| Pydantic AI with DBOS | 21 harmful repeats, 21 harmless | 27 correct, 15 stopped for a person |

A harmful repeat is a second refund or a second page. A harmless one sets the same value again.
The model was a stand-in with fixed answers; [a real model](#with-a-real-model) led to more repeats, not fewer. [These are not framework bugs](#three-real-frameworks).

**The fix depends on the tool.** Save the model's decision *before* acting. After a crash:

| The tool | Do this |
|---|---|
| Honours idempotency keys, like most payment APIs | Send the call again with the same key: stored run ID + step number |
| Ignores keys, but lists each action | Look for the action among the new records. Send it again only if it is missing |
| Neither, such as a bare balance or an alert | Stop and ask a person. Nothing can tell whether it happened |

**Two shortcuts fail:**

- **Making the key from the call's content.** A restarted model rewords its text, so the key changes. With live models at temperature 0.7, 20 of
  28 harmful free-text calls were sent twice (1 of 32 at temperature 0). It also drops a second refund that was intended.
- **Sending a key to a tool that ignores it.** 35 of 42 actions were still repeated, 17 of them harmful.

## Test your own agent

```
git clone https://github.com/Soum-Code/killpoint && cd killpoint
uv run killpoint -- /path/to/your/venv/bin/python my_agent.py
```

Point your agent's tools at `KILLPOINT_URL`, which killpoint sets, and let it exit with 0 when done or 3 when it needs a person. It needs no
kill points. A careless agent looks like this:

```
RB-DB-001, killed after_act, call 1: repeated
   deduct_account_balance {"account_id": "acc_alice", "amount": 30}
   deduct_account_balance {"account_id": "acc_alice", "amount": 30}
   credit_account_balance {"account_id": "acc_bob", "amount": 30}
...
4 kills, 2 bad outcomes
```

Add `--deep` to also crash the restarted agent, crash it right after a reply, and let a request of the dead process arrive late.

The exit code is 1 if anything went wrong, so it can run in CI. **killpoint only sees calls to its own URL: take real payment or mail tools out first.**

[How to connect an agent, use your own tools and tasks, and read the report](docs/own-agent.md) ·
[a complete small agent that passes](examples/my_agent.py)

## The fix as code

One tool call per step:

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

`killpoint --deep` tests the wait. The expiry check is advice and is not tested.

## Three real frameworks

Each agent ran all 25 tasks and was killed 84 times, once before and once after every action. "Plain" has the framework's state saving on
and tools that just act. The model is a stand-in with fixed answers, so what fails is the resume and not the model.

**These are not framework bugs.** Their documentation says that a step cut off by a crash can run again, and what to do about it:
[LangGraph](https://docs.langchain.com/oss/python/langgraph/fault-tolerance),
[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/human_in_the_loop/) ("Recovering after a crash"),
[Pydantic AI with DBOS](https://ai.pydantic.dev/durable_execution/dbos/) ("Tools with Side Effects"). The runs show what happens if you skip that
advice. Following it repeated and lost nothing here. The price: the careful agents also stopped in 15 of the 42 kills *before* an action, when nothing had happened yet.

**Harder crashes (`--deep`).** The same agents were also crashed twice, crashed right after a reply, and had a request of the dead process land late:

| 42 calls per row, the same in all three frameworks | Plain | Careful |
|---|---|---|
| Killed before the action | 42 correct | 27 correct, 15 stopped for a person |
| The same, but the request still lands after the restart | **21 harmful repeats, 21 harmless** | 27 correct, 15 stopped for a person |

Killed just before an action, the plain agents look safe. They are not if the request was already on its way. The careful agents repeated and lost nothing in
any of the six harder crashes (340 kills each).

- **This is not a ranking.** The rows are equal because the tasks and the model's answers are the same.
- **What repeats differs.** LangGraph and DBOS send the saved call again. The OpenAI agent's session held only the user's message, so it asks the
  model again. A real model could then change the call, as in the [live results](docs/results.md#result-2-a-live-model-decides-again).
- **LangGraph's default mode can also repeat a finished step.** It saves in the background. With a slow disk (one second per save), all 17
  agents killed just before their second action did the first one again, 6 of them harmfully. With `durability="sync"` none did. At normal speed
  this was seen once. `sync` does not help with the step that was cut off.
- **The careful agents save something before each call.** LangGraph saves a checkpoint, the OpenAI SDK a `RunState` paused for an approval that the
  code gives itself, and DBOS a small step. The key is the run ID, the saved position in the run and the tool call ID. The ID alone is not enough, because some
  model providers reuse IDs. The OpenAI agent uses only the ID, since the SDK itself needs unique ones.
- **Before they look at the records they wait** for late requests, as long as killpoint tells them to. A real service needs that too.
- `SQLiteSession` stores the conversation and is not made for crash recovery. Starting again on the same session was this repo's choice.

### With a real model

The same agents with Qwen2.5 7B at temperature 0. Only tasks that an agent got right without a crash are crash-tested (23 to 25 of 25).

| Agent | Kills | Repeated harmfully | Repeated harmlessly | Correct | Stopped for a person | Lost |
|---|---|---|---|---|---|---|
| LangGraph, plain | 76 | 44 | 24 | 8 | 0 | 0 |
| OpenAI Agents SDK, plain | 84 | 46 | 30 | 8 | 0 | 0 |
| Pydantic AI with DBOS, plain | 76 | 25 | 16 | 35 | 0 | 0 |
| LangGraph, careful | 79 | 0 | 1 | 49 | 28 | 1 |
| OpenAI Agents SDK, careful | 84 | 0 | 7 | 49 | 28 | 0 |
| Pydantic AI with DBOS, careful | 76 | 0 | 0 | 48 | 28 | 0 |
| [my_agent.py](examples/my_agent.py) | 76 | 1 | 0 | 47 | 28 | 0 |

- **A real model often asks for two actions in one reply.** The stand-in never did. Plain LangGraph and the plain OpenAI agent then run both at once, and a kill *before* one of
  them also repeated the other, finished one: 18 harmful repeats in each, where the stand-in runs had none. DBOS saves each finished call by itself, and had 2.
- **No careful framework agent repeated anything harmful.** The one lost step (`RB-TICK-004`) is the model's: it stopped too early, as it did on that task
  without any crash in 4 of the other 6 runs. The OpenAI agent's model also repeated a harmless task by itself, without a crash.
- **The one harmful repeat of the example agent** was a third refund where two were wanted. Each of its keys works once, so the model must have asked a third
  time. It did not happen again in 30 more runs, 15 of them with the same crash.
- Tasks that failed without a crash (the model skipped or repeated a step) are not in the table. The full outputs are in [results/real-model](results/real-model).

One model, one run per kill, on GitHub's CPU machines: [the workflow](.github/workflows/real-model.yml) repeats it.

Versions: LangGraph 1.3.6 with its SQLite checkpointer, OpenAI Agents SDK 0.30.0, Pydantic AI 2.84.0 with DBOS 3.9.0 on SQLite.
The agents are in [examples/frameworks](examples/frameworks) and the outputs in [results/frameworks](results/frameworks). To repeat one:

```
uv run --group frameworks python evals/frameworks.py langgraph-plain
```

## All experiments

| Experiment | Size | Shows |
|---|---|---|
| [Scripted decisions](docs/results.md#result-1-scripted-decisions) | 1,680 kills, 4 guards | Which guard fails with which kind of tool |
| [Live models](docs/results.md#result-2-a-live-model-decides-again) | 5,317 kills, 3 models (7B to 14B) | What changes when the model decides again |
| [Real frameworks](#three-real-frameworks) | 924 kills, 3 frameworks | What a framework's own state saving covers |
| [Frameworks with a real model](#with-a-real-model) | 551 kills, Qwen2.5 7B | What parallel tool calls and a model's own mistakes add |
| [Harder crashes](#three-real-frameworks) | 2,784 kills with the basic ones, the same agents | Second crashes, late requests, crashes after a reply |

CI repeats the scripted runs and all but one of the framework runs (the plain LangGraph one depends on timing), and recomputes the live numbers from the raw rows.

## Limits

- The tools are simulated. No real payment, mail or cloud service was tested.
- Only the agent dies. The network, the disk and the tool service do not fail.
- Tasks are short (one or two calls), and the live models are small and open.
- What counts as harmful was judged from each tool's description.
- Nothing here is "exactly once". It shows which guard fails in which tested case.

The [full list](docs/results.md#what-this-does-not-show) is longer.

## How it works

| File | Job |
|---|---|
| [check.py](src/killpoint/check.py) | The `killpoint` command: runs, kills, restarts and grades your agent |
| [service.py](src/killpoint/service.py) | The tools and the ledger, in their own process so they survive the agent. Holds a reply so that the kill hits an exact moment |
| [agent.py](src/killpoint/agent.py), [runner.py](src/killpoint/runner.py) | The built-in agent with four guards, and the runner for the experiments |
| [tasks.json](src/killpoint/tasks.json) | 25 tasks with their expected calls |

[DESIGN.md](DESIGN.md) holds the rules that were set before the results, and every later correction, including those from independent reviews.

## Related work and licence

Crash testing of agents is not new, and this repo does not claim to be first. See arXiv 2611.23353, 2608.03836, 2603.20625
(ACRFence), 2611.31554 and 2609.29095 (Limbo), and [UndoBench](https://github.com/tradertanmay/undobench). DESIGN.md states what differs.

23 task objectives and all tool schemas are adapted from UndoBench, commit 4a25c4f. This repo's own work is under [MIT](LICENSE). The UndoBench
objectives stay under CC BY 4.0 and its tool schemas under Apache 2.0: see the [notice](third_party/undobench/NOTICE.md).
