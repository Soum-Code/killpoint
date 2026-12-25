# Test your own agent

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
| `KILLPOINT_LATE` | For how many seconds after a restart a request of the dead process can still arrive: 10 with `--deep`, else 0 |

What it can call:

| Request | Answer |
|---|---|
| `GET $KILLPOINT_URL/tools` | `tools` in OpenAI format, and `support` for each: `key`, `readback` or `opaque` (neither) |
| `POST $KILLPOINT_URL/tools/NAME` | Does it. The body is the arguments as JSON. Send an `Idempotency-Key` header if you use one. 409 means that the key was used for another request |
| `GET $KILLPOINT_URL/tools/NAME` | The arguments of every earlier call to that tool, oldest first (`readback` tools only) |

It must exit with 0 when the task is done, or 3 when it stops for a person. Stopping is counted but is not a failure, so look at how often it happens.
The command exits with 1 if anything was repeated, lost or wrong, or if the agent broke, with or without a crash, so it can run in CI. A repeat of an *absorbed* call (see [Result 1](results.md#result-1-scripted-decisions)) is only reported.

[examples/my_agent.py](../examples/my_agent.py) is a complete agent of about 80 lines that passes. Try it with any OpenAI-compatible server:

```
uv run killpoint --only RB-PAY-001 -- python examples/my_agent.py http://localhost:11434/v1 qwen2.5:7b-instruct
```

## The deep test

`--deep` adds six harder crashes to the two basic ones, for every call:

| In the report | What happens |
|---|---|
| `after_reply` | The agent got the reply and goes on. It dies a moment later, for example before it has saved the result |
| `late` | The agent dies while its request is under way. The request takes effect about 9 seconds after the restart |
| `before_act + before_act`, `before_act + after_act`, `after_act + before_act`, `after_act + after_act` | The restarted agent is killed as well, at the first call that it makes |

- **To pass `late`**, an agent that looks at the records must first wait `KILLPOINT_LATE` seconds. If it looks at once, it finds nothing, acts again, and then the old
  request lands too. A tool that honours keys needs no wait. If your agent needs more than 9 seconds to start, the request lands before it looks, and this test is too easy.
- **`not reached`** means that the planned crash did not come and the result was right: the agent had already finished, or made no further call after the first crash.
  A very fast agent often finishes before the `after_reply` kill, which comes about a tenth of a second after the reply.

## Your own tools

 `--tasks FILE` replaces the 25 tasks. A tool that adds something when repeated is `adds`, otherwise `absorbed`.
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
time it starts. The simulated tools answer `{"status": "ok"}` and nothing else. The full set starts your agent about 190 times (up to 870 with `--deep`), so use `--only` first if
the model costs money. `--workers` sets how many run at once (4) and `--timeout` the seconds per start (120).
