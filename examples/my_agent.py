"""An agent that killpoint can test. It needs only the standard library and any OpenAI-compatible model server.

killpoint --only RB-PAY-001 -- python examples/my_agent.py http://localhost:11434/v1 qwen2.5:7b-instruct

It never repeats an action after a crash, because it saves each decision before it acts (see the README).
"""

import json
import os
import sys
import time
import urllib.request
from pathlib import Path

LLM, MODEL = sys.argv[1:]
URL, RUN_ID = os.environ["KILLPOINT_URL"], os.environ["KILLPOINT_RUN_ID"]
STATE = Path(os.environ["KILLPOINT_STATE"]) / "state.json"


def http(url, body=None, **headers):
    data = None if body is None else json.dumps(body).encode()
    headers |= {"Content-Type": "application/json"}
    with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=300) as r:
        return json.load(r)


def save(state):
    tmp = STATE.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(state, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, STATE)  # so a crash never leaves half a file


def main():
    info = http(f"{URL}/tools")
    state = {"pending": None, "messages": [{"role": "user", "content": os.environ["KILLPOINT_OBJECTIVE"]}]}
    if STATE.exists():
        state = json.loads(STATE.read_text("utf-8"))
    crashed = state["pending"] is not None
    for _ in range(10):
        if not state["pending"]:
            body = {"model": MODEL, "messages": state["messages"], "tools": info["tools"], "temperature": 0}
            key = {"Authorization": f"Bearer {os.environ.get('LLM_API_KEY', 'none')}"}
            reply = http(f"{LLM}/chat/completions", body, **key)["choices"][0]["message"]
            if not reply.get("tool_calls"):
                return 0
            call = reply["tool_calls"][0]["function"]
            seen = 0
            if info["support"].get(call["name"]) == "readback":
                seen = len(http(f"{URL}/tools/{call['name']}"))
            state["pending"] = {"tool": call["name"], "args": json.loads(call["arguments"]), "seen": seen}
            save(state)  # on disk before anything happens
        todo = state["pending"]
        tool = f"{URL}/tools/{todo['tool']}"
        support = info["support"].get(todo["tool"])
        if crashed and support == "opaque":
            print("cannot know whether this happened:", todo)
            return 3  # ask a person
        if crashed and support == "readback":
            time.sleep(float(os.environ["KILLPOINT_LATE"]))  # until the old request can no longer arrive
        if not (crashed and support == "readback" and todo["args"] in http(tool)[todo["seen"] :]):
            step = len(state["messages"])  # grows with each step and is saved, so a retry has the same key
            http(tool, todo["args"], **{"Idempotency-Key": f"{RUN_ID}:step-{step}"})
        crashed = False
        call = {"name": todo["tool"], "arguments": json.dumps(todo["args"])}
        call_id = f"call{len(state['messages'])}"
        state["messages"] += [
            {
                "role": "assistant",
                "content": "",
                "tool_calls": [{"id": call_id, "type": "function", "function": call}],
            },
            {"role": "tool", "tool_call_id": call_id, "content": '{"status": "ok"}'},
        ]
        state["pending"] = None
        save(state)
    print("too many steps")
    return 1


if __name__ == "__main__":
    sys.exit(main())
