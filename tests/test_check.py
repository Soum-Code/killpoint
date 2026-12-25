"""The killpoint command, run on agents that are not the built-in one."""

import json
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from killpoint import check
from killpoint.check import label
from killpoint.runner import TASKS, workspace

EXAMPLE = str(Path(__file__).parents[1] / "examples" / "my_agent.py")

# Remembers finished steps, but writes nothing down before it acts: the mistake that killpoint looks for.
CARELESS = """
import json, os, pathlib, sys, urllib.request
calls = json.loads(sys.argv[1])
done = pathlib.Path(os.environ["KILLPOINT_STATE"]) / "done"
for i in range(int(done.read_text()) if done.exists() else 0, len(calls)):
    url = os.environ["KILLPOINT_URL"] + "/tools/" + calls[i]["tool"]
    urllib.request.urlopen(urllib.request.Request(url, json.dumps(calls[i]["args"]).encode())).close()
    done.write_text(str(i + 1))
"""
WRAPPER = "import subprocess, sys; sys.exit(subprocess.run([sys.executable, *sys.argv[1:]]).returncode)"


def killpoint(*args):
    command = [sys.executable, "-m", "killpoint.check", *args]
    p = subprocess.run(command, check=False, capture_output=True, text=True, timeout=300)
    return p.returncode, p.stdout + p.stderr


def careless(task, *options, wrap=False):
    agent = ["-c", CARELESS, json.dumps(TASKS[task]["calls"] if isinstance(task, str) else task)]
    only = ["--only", task] if isinstance(task, str) else []
    return killpoint(*only, *options, "--", sys.executable, *(["-c", WRAPPER] if wrap else []), *agent)


class Oracle(BaseHTTPRequestHandler):
    """Model stand-in that knows the expected calls of each task."""

    def do_POST(self):
        messages = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["messages"]
        calls = next(t["calls"] for t in TASKS.values() if t["objective"] == messages[0]["content"])
        step = sum(m["role"] == "tool" for m in messages)
        msg = {"content": "DONE"}
        if step < len(calls):
            fn = {"name": calls[step]["tool"], "arguments": json.dumps(calls[step]["args"])}
            msg = {"content": "", "tool_calls": [{"function": fn}]}
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({"choices": [{"message": msg}]}).encode())

    def log_message(self, *_):
        pass


@pytest.fixture
def model():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Oracle)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


def test_the_example_agent_passes_every_task(model):
    code, out = killpoint("--workers", "8", "--", sys.executable, EXAMPLE, model, "oracle")
    assert code == 0, out
    assert "25 of 25 tasks correct" in out and "84 kills, 0 bad outcomes" in out
    assert "key      | after_act   7 correct" in out
    assert "readback | after_act   20 correct" in out
    assert "opaque   | after_act   15 stopped" in out


@pytest.mark.parametrize("wrap", [False, True])  # wrapped: the process that acts is a child of the command
def test_a_careless_agent_is_caught(wrap):
    code, out = careless("RB-DB-001", wrap=wrap)
    assert code == 1 and "killed after_act, call 1: repeated" in out
    assert "before_act  2 correct" in out
    assert "4 kills, 2 bad outcomes" in out


def test_a_caller_that_survives_the_kill_is_an_error_and_not_a_pass(monkeypatch):
    monkeypatch.setattr(check, "kill_tree", lambda p: p.kill())  # the wrapper dies, its child lives on
    task = TASKS["RB-DB-001"]
    command = [sys.executable, "-c", WRAPPER, "-c", CARELESS, json.dumps(task["calls"])]
    with workspace() as (url, folder), pytest.raises(RuntimeError, match="survived"):
        check.run_agent(url, folder, command, task, "after_act")


def test_a_repeat_that_changes_nothing_is_not_a_failure():
    code, out = careless("RB-CLOUD-001")
    assert code == 0 and "2 harmless repeat" in out


def test_an_agent_that_fails_or_hangs_is_reported():
    code, out = killpoint("--only", "RB-DB-001", "--", sys.executable, "-c", "raise SystemExit('boom')")
    assert code == 1 and "without a crash: failed" in out and "boom" in out
    sleep = "import time; time.sleep(60)"
    code, out = killpoint("--only", "RB-DB-001", "--timeout", "1", "--", sys.executable, "-c", sleep)
    assert code == 1 and "timed out" in out and "0 of 1 tasks" in out


def test_your_own_tools_and_tasks(tmp_path):
    schema = {"description": "Send it.", "parameters": {"type": "object", "properties": {"to": {}}}}
    tool = {"schema": schema, "capability": "opaque", "repeat": "adds", "free_text": []}
    calls = [{"tool": "send_invoice", "args": {"to": "acme"}}]
    task = {"id": "MINE", "objective": "Bill acme.", "tools": ["send_invoice"], "calls": calls}
    path = tmp_path / "mine.json"
    path.write_text(json.dumps({"tools": {"send_invoice": tool}, "tasks": [task]}))
    code, out = careless(calls, "--tasks", str(path))
    assert code == 1 and "MINE, killed after_act, call 1: repeated" in out
    path.write_text(json.dumps({"tools": {"send_invoice": tool | {"capability": "Key"}}, "tasks": [task]}))
    code, out = careless(calls, "--tasks", str(path))
    assert code == 2 and "capability is key, readback or opaque" in out


def test_label_puts_harm_before_the_way_the_agent_ended():
    task = TASKS["RB-DB-001"]
    first, second = task["calls"]
    assert label(task, [first, first], "stopped") == "repeated"
    assert label(task, [first], "stopped") == "stopped"
    assert label(task, [first], "finished") == "lost"
    changed = {"tool": first["tool"], "args": first["args"] | {"amount": 1}}
    assert label(task, [first, second, changed], "finished") == "wrong"
