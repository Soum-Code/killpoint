# killpoint: design

## Question
An AI agent is killed after a tool acted but before that was recorded. On restart its model must decide again.
Which duplicate-prevention methods then fail, how often, and does saving the decision first fix it?

## What is not new (do not claim it)
- Killing real processes and reconciling afterwards: arXiv 2611.23353, 2608.03836.
- That regenerated calls can defeat content-derived or model-supplied keys: ACRFence (2603.20625), 2611.31554,
  Rubicon (Zenodo 23362959, 29 of 66 recoveries regenerated the key).
- Lost-acknowledgement behaviour of models: UndoBench, Limbo (2609.29095).

## What this measures
Not found in the papers above, from partial reading (absence is not proven):
1. saved versus regenerated decision as a controlled factor, after a real kill, on the same tasks;
2. which argument fields change, split into structured fields (ids, amounts, enums) and free text;
3. greedy decoding versus one preset temperature (0.7), both always reported.

## Parts
- `service.py`: FastAPI tool service in its own process with an SQLite effect ledger. It outlives the agent.
  A tool is `key` (accepts an idempotency key), `readback` (state can be queried) or `opaque` (neither).
- `agent.py`: separate process. Loop: decide, optionally save the decision, act, [kill point], checkpoint.
- `runner.py`: starts both, waits until the agent reports that it reached the kill point and is blocked there,
  kills it for real (`Popen.kill`: SIGKILL on Linux, TerminateProcess on Windows), restarts it, grades.
- `tasks.json`: UndoBench objectives and tool schemas (CC BY 4.0 / Apache-2.0, commit 4a25c4f). Expected calls are
  written by hand from the objectives. UndoBench's own sandboxes are in-memory, so they are not used.
- Drivers: scripted (control) and an OpenAI-compatible chat endpoint (live model).

## Policies
naive | arg_hash (canonicalised) | step_id | saved_decision + step_id | saved_decision + readback, escalate if opaque

## Kill points
none (control) | before_act | after_act (before checkpoint) | after_checkpoint | during compensation (scripted only)

## Rules set before any result
- Run the scripted matrix first; report it as pass/fail per task, with no confidence intervals.
- Naive replay must duplicate at `after_act`, or the harness is wrong.
- Gate for the live arm: at least 60% of no-crash runs correct. Otherwise try one other model, then publish scripted only.
- Main live comparison: same model, saved minus regenerated, only on runs whose no-crash control is correct.
  Bootstrap over tasks.
- Resampling study: freeze the context before each side-effecting call, sample the call many times, compare fields.
- Always count escalations separately, so a policy cannot win by always escalating.
- Report null results. No "first", no "exactly-once" claims. No UI, Kubernetes or multi-agent parts.

## Where it runs
Scripted matrix and tests: any laptop CPU and CI. Live arm: free Kaggle T4 (login works), whole harness inside the
Linux kernel. Other Docker containers on the author's laptop are unrelated: never stop them.

## Changes made while building, before the full live run
- Two models, one per T4: Qwen2.5 7B, and the first of Llama 3.1 8B, Mistral Nemo 12B, Granite 3.3 8B and Hermes 3 8B
  that passes the no-crash gate. Set after a 4-task pilot in which Llama got 1 of 4 no-crash runs right.
- Pilot findings that changed the harness: the restart notice was repeated before every later decision, which made
  models loop and inflated duplicates, so it now appears once; numbers sent as text are converted by the schema.
  Pilot numbers are discarded.
- Added a notice arm: the restarted model is told that its last action may or may not have completed. Without the
  notice, a restart sends the very same request, so greedy decoding has little reason to change its answer.
- Dropped the "during compensation" kill. PAY-002 needs a charge ID from an earlier result, which the tools do not
  return. To this harness a compensating call is one more step, and every step is already a kill target.
- Dropped DBOS. It would test DBOS's own journal, which is the saved-decision arm again, and add a dependency.
- 23 of UndoBench's 36 tasks qualify under the rule in `evals/build_tasks.py`. Two own tasks need the same call
  twice on purpose, because a content hash cannot tell that from a retry.
- A guard only gets the tool support it needs in the live arm, so failures there come from the decision.
- Fixed after an adversarial review, before the full live run: the notice no longer points at a confirmed action;
  read-back compares structured fields only and only looks at effects made since the interrupted step; a key reused for a
  different request is refused (`key_conflict`), as payment APIs do; "extra effect" (duplicate or changed repeat) is
  reported beside "duplicate", because a repeat with a changed amount is not an identical duplicate.
- The restarted request uses a different seed from the first attempt, as an API call without a seed would.
- The control and the first attempt share a seed, so the comparison is conditional on a correct first decision.

### Round 2 of the live run, written before it started

In round 1 only `qwen2.5:7b-instruct` passed the no-crash gate (25 of 25 tasks). `llama3.1:8b` got 11, `hermes3:8b` 9,
`mistral-nemo:12b` 8 and `granite3.3:8b` 0. They mostly stopped before the task was finished. One model is thin evidence,
so round 2 tries `ministral-3:14b` (then `ministral-3:8b`) from another family and `qwen2.5:14b-instruct` for size.

These were picked after the round 1 results were seen, but whether they are used depends only on the no-crash gate.
Same tasks, seeds, prompts, code and 60% gate. Every model that passes is reported, whatever it shows. If none passes,
the result stays a one-model result and says so. There is no round 3.

Outcome: `qwen2.5:14b-instruct` (100%) and `ministral-3:8b` (96%) passed; `ministral-3:14b` (32%) failed. Both are in the README.

### Changes after round 2, from an independent review

No live run was repeated. The raw rows are unchanged.

- The scripted matrix also runs `after_act` with each tool's own support. Until then every published kill used the same support for all
  tools, and the README did not say at the top that a saved decision needs a tool that honours the key.
- The free-text split now looks at the killed call and not at the whole task: 31 of 43 runs, where it used to say 31 of 58.
- The argument hash no longer ignores letter case, and large whole numbers stay exact, because `aB1` and `Ab1` can be two accounts.
  Regrading every live row with the new rule changes no grade, and `live.json` uses it for how often calls changed. The live runs
  themselves used the old, more forgiving hash. A repeat that differed only in case was absorbed then and would be an extra
  effect now, so the reported argument-hash failures may be slightly low.
- Agent runs now keep the model's last text reply, and the gate prints server errors, so a parsing or connection fault can be told apart
  from a weak model.
- An agent that crashed with a long traceback could hang the runner on Windows, because nobody was reading the error pipe. Errors now go to a file.
  The published live runs were on Linux, where that pipe is far larger, and every planned run has a row.

### Changes after a second independent review

Again no live run was repeated and the raw rows are unchanged.

- Every repeated call was counted alike, although many would do no harm. Each tool now has a `repeat` label, `adds` or `absorbed`, and both
  result sets are split by it. The labels were made after the results were seen. Doubtful tools count as absorbed, which works against the
  headline. The free-text finding holds for calls that add: 20 of 28 runs, next to 31 of 43 overall.
- The README now recommends a step-number key with the saved decision (216 of 216 correct) and not just "a key". The argument hash also had
  no extra effects, but lost an intended repeat in 18 of 216.
- Read-back needs a record of each action, not just the state. A test now shows how an identical call by someone else fools it.
- A test covers an intended repeat with a crash before the action. Before, only the scripted matrix in CI covered that.
- The hang fix from the review before introduced a race on Windows: 6 of 300 killed agents saw their input close before the kill reached them
  and ran on past the kill point. The runner now waits for the process to be dead first. The check in `scripted.py` that no guard must
  always duplicate caught it. No published row came from that version.

### Gaps closed after that

- The restarted agent can be killed too (`second_kill`). Reconcile is tested with all four pairs of kill points for each kind of tool.
- CI runs the tests and the whole scripted matrix on Windows as well, because both runner bugs above appeared only there.

### Changes after a third independent review

- Keys were only `step-0` or a bare hash, and the simulated service kept them apart by run. With one key namespace, as a real API has per
  account, a second job's refund was taken for a retry and silently skipped. The service now has one namespace, the agent puts the
  stored run ID in every key, and a test runs the same refund in two jobs. Each published run already had its own namespace, so the
  results do not change.
- The README now has the order of steps to copy, says that the agent is built in, and says that the free-text runs simulate key support.

### Changes after a fourth independent review

- Six tools that only change a number (balances, stock, quota, instance count) were labelled as readable, although the README says that a
  balance is not enough. UndoBench's source shows that they keep no record. They now count as offering neither, so with each tool's own
  support reconcile gives 27 correct and 15 stopped, where it used to say 35 and 7. The live kills assign support by arm and do not change.
- The README opening is shorter and names the temperature: 20 of 28 at 0.7, but 1 of 32 at 0 without the restart notice.
- The recipe now covers a request still under way, keys that expire, the end of the job, and the result of a skipped call.

## Testing someone else's agent

- The built-in agent reports its own kill points. An outside agent cannot be asked to, so there the tool service holds the chosen call, before
  or after it commits, and the runner kills the agent while it waits. This works for any language and needs no change to the agent's loop.
- The runner kills the whole process tree, since `uv run`, `npm` and a Windows venv start the real process as a child. The held connection must
  then close. If it stays open, the caller is still alive (say, in a container), and the test stops with an error instead of giving a verdict.
- The kill at the call covers the dangerous window and the moment before it. The basic test has no kill between the checkpoint and the next call; `--deep` adds one shortly after the reply.
- Only tasks that the agent gets right without a crash are crash-tested, the same rule as for the live models.
- Harm comes first in the verdict: an agent that repeats a payment and then stops for a person counts as repeated.

### Changes after a fifth independent review

- The command could exit with 0 for a broken agent: failures without a crash were printed but not counted, and a run whose kill never came was
  shown as "not reached" even if its work was lost. Both now count. "Not reached" is left for runs that were correct without being killed.
- Kill points followed the expected calls. An agent that made an extra harmless call had its last call never tested. The kill points now follow
  the calls made in the run without a crash, and the table names the tool whose call was really killed.
- A harmless repeat without a crash no longer excludes a task from crash testing.
- The report no longer breaks on Windows when an agent prints characters that the pipe cannot encode.

### The deep test

- Added because three limits were listed that the tool service could remove: a second crash, a crash between calls, and a request that lands late.
- **Second kill:** at the first call that the restarted agent makes, before or after it takes effect. Reading records is not a call.
- **After a reply:** the runner kills as soon as it sees that the reply went out. The exact moment varies, so CI does not compare those counts.
- **Late request:** it takes effect 9 seconds after the restart and the agent is told 10, so that an agent that waits in full is never blamed. The time
  counts from the start of the process, because the runner cannot see when the agent looks. A process that needs more than 9 seconds to start gets an easy test.
- A seventh independent review found that the wait counted against `--timeout`, that agents which stopped after the first of two crashes were
  shown as "not reached", and that the careful LangGraph agent lost an action if the model asked for two identical calls in one reply. It now takes
  one call per reply, and a run with a model that asks for all calls at once tests it.
- A later review found that a second, malformed call in the same reply stayed in the careful LangGraph agent's saved messages. A strict provider then refuses
  every later request, so the job never ended after its action. The agent now drops such calls, and the same run sends one.

## Framework agents

- One plain and one careful agent per framework, written from the documentation of the pinned version. Plain has the framework's persistence on.
  Careful adds only what the documentation offers. LangGraph also ran with `durability="sync"`, since a reader would ask for it.
- `durability="exit"` was left out: LangGraph's documentation says that it cannot recover from a crash of the process.
- The model has fixed answers and gives each tool call a new ID, as a real model does. An ID that repeats would make a key look stable when it is not.
- The outcome was open when the agents were written.
- When CI repeated the runs, one plain LangGraph run differed: a kill *before* the second call had repeated the first. The default `async` mode
  saves in the background, so the save was probably not finished. 204 more such kills at normal speed did not show it again. With one second added to each save, all
  of them did, and none with `sync`. The slow-disk runs were added because of this, after the first results. CI does not compare the plain
  run at normal speed, because it depends on this race.
- A sixth independent review corrected the framework section. The OpenAI agent asks the model again and does not repeat a saved call. The careful
  LangGraph key used only the call ID, which loses an intended repeat if a provider reuses IDs: the key now has the position too, and
  a run with reused IDs tests it. The careful OpenAI agent stopped for a person even when the session already held the result: it now goes on.

### The framework agents with a real model

- Qwen2.5 7B, because it passed the no-crash gate of the earlier live runs. It ran on GitHub's CPU machines, since the free Kaggle GPU quota was used up. All agents
  run at temperature 0. Only the basic kills were run, because a full run of one agent takes about an hour.
- The careful LangGraph agent was fixed for two calls in one reply (see the seventh review) while these runs were under way. Its published result is a
  second run with the fix. The run before the fix also repeated and lost nothing after a crash, but stopped for a person 38 times in 76 kills, 10 more than its tools need, because a call that
  had to stop also stopped the one next to it.
- The third refund of the example agent was followed up with 30 runs of that one task, 15 without a crash and 15 with it. All sent two.
