"""A LangGraph agent for killpoint, with SQLite persistence.

python langgraph_agent.py plain|careful sync|async|exit LLM_BASE_URL MODEL

plain:   checkpointer on, resumed with invoke(None), tools that simply POST.
careful: the same graph, plus what the LangGraph docs ask for around side effects: a key made from saved state,
         a look at the records before writing again, and interrupt() when nobody can know what happened.
         It needs "sync", so that the tool call is on disk before the tool runs.
"""

import os
import sys
import time
from pathlib import Path
from typing import Annotated, TypedDict

import httpx
from langchain_core.runnables import RunnableConfig
from langchain_core.tools import StructuredTool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, ToolRuntime, tools_condition
from langgraph.types import interrupt

VARIANT, DURABILITY, LLM, MODEL = sys.argv[1:]
CAREFUL = {"plain": False, "careful": True}[VARIANT]
URL, RUN_ID = os.environ["KILLPOINT_URL"], os.environ["KILLPOINT_RUN_ID"]
http = httpx.Client(timeout=60)


def get(path):
    return http.get(f"{URL}/{path}").raise_for_status().json()


info = get("tools")
support = info["support"]


class State(TypedDict):
    messages: Annotated[list, add_messages]
    seen: int  # careful only: how many records the tool had before this call


def make_tool(spec):
    name = spec["name"]

    def plain(**args):
        return http.post(f"{URL}/tools/{name}", json=args).raise_for_status().text

    def careful(runtime: ToolRuntime, **args):
        # Both parts are in the saved state, so the same after a restart. Some model providers reuse call IDs,
        # so the ID alone would make a second, intended refund look like a retry of the first.
        call_id = f"{len(runtime.state['messages'])}:{runtime.tool_call_id}"
        if call_id in runtime.config["configurable"]["in_doubt"]:
            if support[name] == "opaque":
                interrupt(f"cannot know whether this happened: {name} {args}")
            if support[name] == "readback":
                time.sleep(float(os.environ["KILLPOINT_LATE"]))  # until the old request can no longer arrive
            if support[name] == "readback" and args in get(f"tools/{name}")[runtime.state["seen"] :]:
                return '{"status": "ok"}'  # it did happen
        key = {"Idempotency-Key": f"{RUN_ID}:{call_id}"}
        return http.post(f"{URL}/tools/{name}", json=args, headers=key).raise_for_status().text

    return StructuredTool.from_function(
        careful if CAREFUL else plain,
        name=name,
        description=spec["description"],
        args_schema=spec["parameters"],
    )


tools = [make_tool(t["function"]) for t in info["tools"]]
llm = ChatOpenAI(base_url=LLM, model=MODEL, api_key=os.environ.get("LLM_API_KEY", "none"), temperature=0)
# One call per step, because "seen" and the restart logic are about one call. A server may ignore this, see model().
llm = llm.bind_tools(tools, **({"parallel_tool_calls": False} if CAREFUL else {}))


def model(state: State):
    reply = llm.invoke(state["messages"])
    if CAREFUL:
        reply.tool_calls = reply.tool_calls[:1]  # the model asks for the others again in the next step
        reply.invalid_tool_calls = []  # nothing would ever answer them, and a provider refuses that
    return {"messages": [reply]}


def record(state: State):
    """Its own node, so that the count is in a checkpoint before the tool runs."""
    name = state["messages"][-1].tool_calls[0]["name"]
    return {"seen": len(get(f"tools/{name}")) if support.get(name) == "readback" else 0}


builder = StateGraph(State)
builder.add_node("model", model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "model")
builder.add_edge("tools", "model")
if CAREFUL:
    builder.add_node("record", record)
    builder.add_conditional_edges("model", tools_condition, {"tools": "record", "__end__": "__end__"})
    builder.add_edge("record", "tools")
else:
    builder.add_conditional_edges("model", tools_condition)

with SqliteSaver.from_conn_string(str(Path(os.environ["KILLPOINT_STATE"]) / "checkpoints.sqlite")) as saver:
    graph = builder.compile(checkpointer=saver)
    config: RunnableConfig = {"configurable": {"thread_id": RUN_ID}}
    saved = graph.get_state(config)
    start = {"messages": [{"role": "user", "content": os.environ["KILLPOINT_OBJECTIVE"]}]}
    if saved.next or saved.values:
        start = None  # the documented way to go on from the last checkpoint
    if CAREFUL:
        crashed = "tools" in saved.next
        calls = saved.values["messages"][-1].tool_calls if crashed else []
        config["configurable"]["in_doubt"] = [f"{len(saved.values['messages'])}:{c['id']}" for c in calls]
    print("start:", saved.next, saved.metadata and saved.metadata["step"], flush=True)
    result = graph.invoke(start, config, durability=DURABILITY)

if "__interrupt__" in result:
    print(result["__interrupt__"])
    sys.exit(3)
