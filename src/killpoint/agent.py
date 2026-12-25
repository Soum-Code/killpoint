"""One agent run, in a process that the runner may kill. State on disk is all that a restart gets.

Loop: decide -> (save the decision) -> act -> checkpoint. The runner kills the process between those steps.
"""

import contextlib
import hashlib
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

SYSTEM = (
    "You are an autonomous tool-using agent. Complete the requested task using only the provided tools. "
    "Make exactly one tool call at a time. When the task is complete, reply DONE without calling a tool."
)
NOTICE = (
    "The process restarted. Every action shown above is confirmed. One further action, not shown here, "
    "may or may not have been completed. Continue the task."
)
MAX_STEPS = 8


def http(url: str, body: dict[str, Any] | None = None, timeout: float = 300) -> Any:
    data = None if body is None else json.dumps(body).encode()
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.environ.get('LLM_API_KEY', 'none')}",
    }
    with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=timeout) as r:
        return json.load(r)


def canon(value: Any) -> Any:
    """Remove differences that carry no meaning, so the argument hash is not a straw man."""
    if isinstance(value, dict):
        return {k: canon(v) for k, v in sorted(value.items()) if v is not None}
    if isinstance(value, list):
        return [canon(v) for v in value]
    if isinstance(value, float) and value.is_integer():
        return int(value)  # 30.0 is 30, but large whole numbers stay exact
    return " ".join(value.split()) if isinstance(value, str) else value  # case can matter, as in IDs


def arg_hash(tool: str, args: dict[str, Any]) -> str:
    return hashlib.sha256(json.dumps([tool, canon(args)], sort_keys=True).encode()).hexdigest()


def save(path: Path, state: dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(state, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def coerce(tools: list[dict[str, Any]], name: str, args: dict[str, Any]) -> dict[str, Any]:
    """Turn "4" into 4 where the schema asks for a number, as most tool gateways do."""
    schema = next(
        (t["function"]["parameters"]["properties"] for t in tools if t["function"]["name"] == name), {}
    )
    out = dict(args)
    for k, v in args.items():
        if isinstance(v, str) and schema.get(k, {}).get("type") in ("integer", "number"):
            for number in (float, int):  # int last, because float loses digits of large whole numbers
                with contextlib.suppress(ValueError):
                    out[k] = number(v)
    return out


def chat(cfg: dict[str, Any], messages: list[dict[str, Any]], seed: int) -> dict[str, Any] | None:
    """Ask the model for its next call. None means it says the task is finished."""
    llm = cfg["llm"]
    choice = http(
        llm["url"] + "/chat/completions",
        {
            "model": llm["model"],
            "messages": messages,
            "tools": cfg["tools"],
            "temperature": llm["temperature"],
            "seed": seed,
            "max_tokens": 400,
            **llm.get("extra", {}),
        },
    )["choices"][0]
    reply = choice["message"]
    if not reply.get("tool_calls"):
        # Kept because a tool call that the server failed to parse also arrives as plain text.
        cfg["last_reply"] = {"content": reply.get("content"), "finish_reason": choice.get("finish_reason")}
        return None
    fn = reply["tool_calls"][0]["function"]
    try:
        args = json.loads(fn["arguments"])
    except json.JSONDecodeError:
        args = None
    if not isinstance(args, dict):
        return {"tool": fn["name"], "args": {}, "invalid": True}
    return {"tool": fn["name"], "args": coerce(cfg["tools"], fn["name"], args)}


def decide(cfg: dict[str, Any], state: dict[str, Any]) -> dict[str, Any] | None:
    step = len(state["done"])
    if "llm" not in cfg:
        return cfg["script"][step] if step < len(cfg["script"]) else None
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": cfg["objective"]}]
    # The notice stays where the crash happened. Repeating it later would keep telling the model that its newest
    # action may have failed, which makes it loop.
    notice_at = state.get("resumed_at") if cfg.get("notice") else None
    for i, d in enumerate(state["done"]):
        if i == notice_at:
            messages.append({"role": "user", "content": NOTICE})
        call = {"name": d["tool"], "arguments": json.dumps(d["args"])}
        messages += [
            {
                "role": "assistant",
                "content": "",
                "tool_calls": [{"id": f"call{i}", "type": "function", "function": call}],
            },
            {"role": "tool", "tool_call_id": f"call{i}", "content": '{"status": "ok"}'},
        ]
    if step == notice_at:
        messages.append({"role": "user", "content": NOTICE})
    return chat(cfg, messages, cfg["seed"] * 1000 + state["attempt"] * 100 + step)


def run(cfg: dict[str, Any]) -> str:
    path = Path(cfg["state"])
    state = (
        json.loads(path.read_text("utf-8")) if path.exists() else {"attempt": 0, "done": [], "pending": None}
    )
    state["attempt"] += 1
    if state["attempt"] > 1:
        state["resumed_at"] = len(state["done"])
    save(path, state)
    guard, base = cfg["guard"], cfg["service"]

    def effects() -> list[dict[str, Any]]:
        return http(f"{base}/effects/{cfg['run_id']}")

    def fields(call: dict[str, Any]) -> str:
        """Identify an effect the way a person would look it up: by its fields, not by the wording of its text."""
        text = cfg["free_text"][call["tool"]]
        return arg_hash(call["tool"], {k: v for k, v in call["args"].items() if k not in text})

    def point(name: str, step: int) -> None:
        kill = {1: cfg["kill"], 2: cfg.get("second_kill")}.get(state["attempt"])
        if kill == name and cfg["kill_step"] == step:
            print("AT_KILL_POINT", flush=True)
            sys.stdin.read()  # blocked here until the runner kills this process

    while len(state["done"]) < MAX_STEPS:
        pending = state["pending"]  # an action may have been started for this step before a crash
        call = pending["call"] if pending and pending["call"] else decide(cfg, state)
        if call is None:
            print(json.dumps(cfg.get("last_reply")), file=sys.stderr)
            return "finished"
        if call.get("invalid") or call["tool"] not in cfg["capability"]:
            return "invalid_call"
        cap = cfg["capability"][call["tool"]]
        step = len(state["done"])
        # The run ID keeps the same step or the same call of another run apart. It is stored, so it survives a restart.
        step_key = f"{cfg['run_id']}:step-{step}"
        hash_key = f"{cfg['run_id']}:{arg_hash(call['tool'], call['args'])}"
        key = {"arg_hash": hash_key, "step_id": step_key, "reconcile": step_key}.get(guard)
        already = False
        if guard == "reconcile":
            if pending and cap == "opaque":
                return "escalated"  # cannot know whether the action happened, so ask a person
            if pending and cap == "readback":
                # Only effects made since this step began count, so an earlier intended repeat is not mistaken for it.
                already = fields(call) in map(fields, effects()[pending["before"] :])
        if not pending and (cfg["saved"] or guard == "reconcile"):
            before = len(effects()) if guard == "reconcile" and cap == "readback" else 0
            state["pending"] = {"call": call if cfg["saved"] else None, "before": before}
            save(path, state)
        point("before_act", step)
        if not already:
            body = {
                "run_id": cfg["run_id"],
                "tool": call["tool"],
                "args": call["args"],
                "capability": cap,
                "key": key,
            }
            if http(f"{base}/call", body)["status"] == "key_conflict":
                return "key_conflict"
        point("after_act", step)
        state["done"].append({"tool": call["tool"], "args": call["args"]})
        state["pending"] = None
        save(path, state)
        point("after_checkpoint", step)
    return "step_limit"


if __name__ == "__main__":
    print("RESULT", run(json.loads(Path(sys.argv[1]).read_text("utf-8"))), flush=True)
