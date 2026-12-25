"""Pydantic AI agent made durable with DBOS (SQLite). python pydantic_dbos_agent.py plain|careful LLM_URL MODEL

plain:   each tool call is a DBOS step that POSTs, with no key.
careful: a first step is saved before the call, and the call uses it to stay safe after a crash.
"""

import asyncio
import os
import sys
import uuid
from pathlib import Path

import httpx2 as httpx
from dbos import DBOS, SetWorkflowID
from pydantic_ai import Agent, RunContext, Tool
from pydantic_ai.durable_exec.dbos import DBOSDurability
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

VARIANT, LLM, MODEL = sys.argv[1:]
URL, RUN_ID = os.environ["KILLPOINT_URL"], os.environ["KILLPOINT_RUN_ID"]
DB = Path(os.environ["KILLPOINT_STATE"]) / "dbos.sqlite"
INFO = httpx.get(f"{URL}/tools").raise_for_status().json()
PROCESS = uuid.uuid4().hex  # differs after a restart


class OutcomeUnknown(Exception):
    """The process died around this call and nothing can tell whether it took effect."""


async def request(method: str, name: str, **options):
    async with httpx.AsyncClient(timeout=60) as client:
        return (await client.request(method, f"{URL}/tools/{name}", **options)).raise_for_status().json()


# --- plain ---
@DBOS.step()
async def call_tool(name: str, args: dict) -> dict:
    return await request("POST", name, json=args)


# --- careful ---
@DBOS.step()
async def before_call(name: str) -> dict:
    """Saved before the call. A replayed result has the PROCESS of the process that died."""
    seen = len(await request("GET", name)) if INFO["support"][name] == "readback" else 0
    return {"process": PROCESS, "seen": seen}


@DBOS.step()
async def call_tool_once(name: str, args: dict, key: str, before: dict) -> dict:
    if before["process"] != PROCESS:  # recovered: the call may have been made already
        if INFO["support"][name] == "opaque":
            raise OutcomeUnknown(f"{name} {args}")
        if INFO["support"][name] == "readback":
            await asyncio.sleep(
                float(os.environ["KILLPOINT_LATE"])
            )  # until the old request can no longer arrive
            if args in (await request("GET", name))[before["seen"] :]:
                return {"status": "ok"}
    return await request("POST", name, json=args, headers={"Idempotency-Key": key})


def make_tool(spec: dict) -> Tool:
    name = spec["name"]

    async def run(ctx: RunContext, **args) -> dict:
        if VARIANT == "plain":
            return await call_tool(name, args)
        key = f"{DBOS.workflow_id}:{ctx.run_step}:{ctx.tool_call_id}"  # the key from the Pydantic AI docs
        return await call_tool_once(name, args, key, await before_call(name))

    return Tool.from_schema(run, name, spec["description"], spec["parameters"], takes_ctx=True)


agent = Agent(
    OpenAIChatModel(
        MODEL, provider=OpenAIProvider(base_url=LLM, api_key=os.environ.get("LLM_API_KEY", "none"))
    ),
    name="killpoint_agent",
    model_settings={"temperature": 0},
    tools=[make_tool(t["function"]) for t in INFO["tools"]],
    # Reading records back can only tell calls apart if they run one at a time.
    capabilities=[DBOSDurability(parallel_execution_mode="sequential")]
    if VARIANT == "careful"
    else [DBOSDurability()],
)


@DBOS.workflow()
async def do_task(objective: str) -> str:
    return (await agent.run(objective)).output


async def main() -> int:
    DBOS(config={"name": "killpoint-agent", "system_database_url": f"sqlite:///{DB.as_posix()}"})
    DBOS.launch()  # recovers the workflows that a crash interrupted
    try:
        with SetWorkflowID(RUN_ID):  # an ID that exists already is not started again, only waited for
            handle = await DBOS.start_workflow_async(do_task, os.environ["KILLPOINT_OBJECTIVE"])
        print(await handle.get_result())
        return 0
    except OutcomeUnknown as e:
        print("cannot know whether this happened:", e)
        return 3  # ask a person
    finally:
        DBOS.destroy()


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
