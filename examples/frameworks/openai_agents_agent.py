"""OpenAI Agents SDK agent for killpoint: python openai_agents_agent.py plain|careful LLM_BASE_URL MODEL

plain    SQLiteSession, tools that just act. After a restart it runs again on the same session.
careful  Also saves the SDK's RunState before each tool call: every tool needs approval, the code approves it itself.
         A retry then has the same tool call ID (used in the Idempotency-Key) and the same arguments.
         This needs a model provider that never uses a call ID twice in one run. The SDK relies on that too.
"""

import asyncio
import json
import os
import sys
import urllib.request
from pathlib import Path

from agents import (
    Agent,
    FunctionTool,
    ModelSettings,
    OpenAIChatCompletionsModel,
    Runner,
    RunState,
    SQLiteSession,
    set_tracing_disabled,
)
from openai import AsyncOpenAI

VARIANT, LLM, MODEL = sys.argv[1:]
CAREFUL = VARIANT == "careful"
URL, RUN_ID = os.environ["KILLPOINT_URL"], os.environ["KILLPOINT_RUN_ID"]
STATE = Path(os.environ["KILLPOINT_STATE"])
SAVED = STATE / "run_state.json"


def http(url, body=None, **headers):
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(url, data, {"Content-Type": "application/json"} | headers)
    with urllib.request.urlopen(request, timeout=300) as r:
        return json.load(r)


INFO = http(f"{URL}/tools")
SUPPORT = INFO["support"]
RETRIED = set()  # tool call IDs that an earlier process may have sent already


def make_tool(spec):
    name = spec["name"]
    url = f"{URL}/tools/{name}"

    async def invoke(ctx, arguments):
        args = json.loads(arguments)
        if not CAREFUL:
            return json.dumps(await asyncio.to_thread(http, url, args))
        look = ctx.tool_call_id in RETRIED and SUPPORT[name] == "readback"
        if look:
            await asyncio.sleep(
                float(os.environ["KILLPOINT_LATE"])
            )  # until the old request can no longer arrive
        if look and args in (await asyncio.to_thread(http, url))[ctx.context["seen"] :]:
            return '{"status": "ok"}'  # it did happen
        key = {"Idempotency-Key": f"{RUN_ID}:{ctx.tool_call_id}"}
        return json.dumps(await asyncio.to_thread(http, url, args, **key))

    return FunctionTool(
        name=name,
        description=spec["description"],
        params_json_schema=spec["parameters"],
        on_invoke_tool=invoke,
        strict_json_schema=False,
        needs_approval=CAREFUL,
    )


def save(state):
    tmp = SAVED.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        f.write(state.to_string())
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, SAVED)


async def main():
    set_tracing_disabled(True)
    client = AsyncOpenAI(base_url=LLM, api_key=os.environ.get("LLM_API_KEY", "none"))
    agent = Agent(
        name="Operator",
        instructions="Complete the task with the tools. Do each action once. When all is done, answer DONE.",
        model=OpenAIChatCompletionsModel(model=MODEL, openai_client=client),
        model_settings=ModelSettings(temperature=0, parallel_tool_calls=False if CAREFUL else None),
        tools=[make_tool(t["function"]) for t in INFO["tools"]],
    )
    session = SQLiteSession(RUN_ID, STATE / "session.db")
    fresh = {"context": {"seen": 0}}  # app context: saved inside the RunState

    items = await session.get_items()
    finished = {i["call_id"] for i in items if i.get("type") == "function_call_output"}
    saved = await RunState.from_string(agent, SAVED.read_text("utf-8")) if SAVED.exists() else None
    call = saved.get_interruptions()[0] if saved else None
    if call and call.call_id not in finished:  # we crashed around the call that this state approved
        todo, fresh = saved, {}  # the saved state brings its own context
        if SUPPORT[call.name] == "opaque":
            print("cannot know whether this happened:", call.name, call.arguments)
            return 3  # ask a person
        RETRIED.add(call.call_id)
    else:
        # After a crash the session already holds the task, so nothing new is said.
        todo = [] if items else os.environ["KILLPOINT_OBJECTIVE"]

    while True:
        result = await Runner.run(agent, todo, session=session, **fresh)
        if not result.interruptions:
            return 0
        todo, fresh = result.to_state(), {}
        call = result.interruptions[0]  # one at a time, so that one saved state covers one action
        if SUPPORT[call.name] == "readback":
            result.context_wrapper.context["seen"] = len(http(f"{URL}/tools/{call.name}"))
        todo.approve(call)
        save(todo)  # on disk before anything happens


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
