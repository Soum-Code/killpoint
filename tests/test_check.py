"""The killpoint command, run on agents that are not the built-in one."""

import json
import subprocess
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest
from model_server import Oracle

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


@pytest.fixture
def model():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Oracle)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


def test_the_example_agent_passes_every_task(model):
    code, out = killpoint("--workers", "8", "--", sys.executable, EXAMPLE, model, "oracle")
    assert code == 0, out
    assert "25 of 25 tasks done" in out and "84 kills, 0 bad outcomes" in out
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
        check.run_agent(url, folder, command, task, ("after_act",))


def test_the_example_agent_passes_the_deep_test(model):
    """One task for each kind of tool: a key, a record, neither."""
    tasks = [x for t in ("RB-PAY-001", "RB-STOR-004", "RB-MSG-004") for x in ("--only", t)]
    code, out = killpoint("--deep", "--workers", "8", *tasks, "--", sys.executable, EXAMPLE, model, "oracle")
    assert code == 0, out
    for kind in ("key     ", "readback"):
        for kill in ("late", "before_act + before_act", "before_act + after_act"):
            assert f"{kind} | {kill:23} 1 correct" in out
    assert f"key      | {'after_act + after_act':23} 1 correct" in out  # with a record, nothing is sent again
    for kill in ("late", "before_act + after_act"):  # it stops after the first crash, which must show
        assert f"opaque   | {kill:23} 1 stopped" in out


def test_an_agent_that_looks_without_waiting_repeats_a_late_request(model, tmp_path):
    hasty = tmp_path / "hasty.py"
    source = Path(EXAMPLE).read_text("utf-8")
    hasty.write_text(source.replace('float(os.environ["KILLPOINT_LATE"])', "0"), "utf-8")
    with workspace() as (url, folder):

        def go(agent):
            command = [sys.executable, str(agent), model, "oracle"]
            # The wait of 5 seconds must not count against the time limit of 5 seconds.
            r = check.run_agent(url, folder, command, TASKS["RB-DB-002"], ("late",), 1, timeout=5, late=5)
            return r["label"]

        assert (go(EXAMPLE), go(hasty)) == ("correct", "repeated")


def test_a_crash_after_the_reply_finds_a_slow_save():
    slow = CARELESS.replace("    done.write", "    time.sleep(3)\n    done.write").replace(
        "import json", "import time, json"
    )
    task = TASKS["RB-DB-001"]
    with workspace() as (url, folder):
        command = [sys.executable, "-c", slow, json.dumps(task["calls"])]
        r = check.run_agent(url, folder, command, task, ("after_reply",), 1)
    assert (r["label"], r["kills"]) == ("repeated", 1)


def test_a_repeat_that_changes_nothing_is_not_a_failure():
    code, out = careless("RB-CLOUD-001")
    assert code == 0 and "2 harmless repeat" in out


def test_an_agent_that_fails_or_hangs_is_reported():
    code, out = killpoint("--only", "RB-DB-001", "--", sys.executable, "-c", "raise SystemExit('boom')")
    assert code == 1 and "without a crash: failed" in out and "boom" in out
    sleep = "import time; time.sleep(60)"
    code, out = killpoint("--only", "RB-DB-001", "--timeout", "1", "--", sys.executable, "-c", sleep)
    assert code == 1 and "timed out" in out and "0 of 1 tasks" in out


def own_tasks(path, *tasks):
    """Each task is (id, calls). The tools are pay (takes a key), log (has a record), mail (neither) and tag (absorbed)."""
    kinds = {
        "pay": ("key", "adds"),
        "log": ("readback", "adds"),
        "mail": ("opaque", "adds"),
        "tag": ("opaque", "absorbed"),
    }
    schema = {"description": "d", "parameters": {"type": "object", "properties": {"x": {"type": "integer"}}}}
    tools = {n: {"schema": schema, "capability": c, "repeat": r} for n, (c, r) in kinds.items()}
    rows = [
        {
            "id": i,
            "objective": i,
            "tools": list(kinds),
            "calls": [{"tool": n, "args": {"x": 1}} for n in calls],
        }
        for i, calls in tasks
    ]
    path.write_text(json.dumps({"tools": tools, "tasks": rows}))
    return rows


# Makes the calls listed for its task, always from the start. "pay" carries a stable key. "!" fails.
SCRIPTED = """
import json, os, pathlib, sys, urllib.request
if pathlib.Path(sys.argv[2]).exists(): sys.exit(0)  # progress kept in the wrong place: see the test
for i, name in enumerate(json.loads(sys.argv[1])[os.environ["KILLPOINT_OBJECTIVE"]]):
    if name == "!": sys.stdout.buffer.write("\u2705 boom".encode()); sys.exit(1)
    if name == "forget": pathlib.Path(sys.argv[2]).touch(); continue
    head = {"Idempotency-Key": os.environ["KILLPOINT_RUN_ID"] + name}
    url = os.environ["KILLPOINT_URL"] + "/tools/" + name
    urllib.request.urlopen(urllib.request.Request(url, b'{"x": 1}', head)).close()
"""


def scripted(tmp_path, expected, actual):
    own_tasks(tmp_path / "own.json", *expected.items())
    agent = [sys.executable, "-c", SCRIPTED, json.dumps(actual), str(tmp_path / "progress")]
    return killpoint("--tasks", str(tmp_path / "own.json"), "--workers", "1", "--", *agent)


def test_a_failure_without_a_crash_fails_the_command(tmp_path):
    """One good task used to be enough for success. The printed check mark used to break the report on Windows."""
    expected = {"GOOD": ["pay"], "TWICE": ["mail"], "BROKEN": ["pay"]}
    code, out = scripted(tmp_path, expected, {"GOOD": ["pay"], "TWICE": ["mail", "mail"], "BROKEN": ["!"]})
    assert code == 1 and "TWICE, without a crash: repeated" in out and "boom" in out
    assert "1 of 3 tasks done" in out and "2 kills, 2 bad outcomes" in out


def test_a_run_that_did_nothing_is_lost_and_not_just_unreached(tmp_path):
    code, out = scripted(tmp_path, {"A": ["pay"]}, {"A": ["pay", "forget"]})
    assert code == 1 and "killed before_act, call 1: lost" in out


def test_calls_beyond_the_expected_ones_are_killed_too(tmp_path):
    """The keyed retry and the harmless repeat are allowed. The unguarded mail after them is the bug to find."""
    code, out = scripted(tmp_path, {"A": ["pay", "mail"]}, {"A": ["pay", "pay", "mail"]})
    assert code == 1 and "killed after_act, call 3: repeated" in out
    assert "key      | after_act   2 correct" in out and "opaque   | after_act   1 repeated" in out
    code, out = scripted(tmp_path, {"A": ["tag", "mail"]}, {"A": ["tag", "tag", "mail"]})
    assert code == 1 and "killed after_act, call 3: repeated" in out


def test_the_example_agent_looks_at_new_entries_only(model, tmp_path, monkeypatch):
    path = tmp_path / "own.json"
    (task,) = own_tasks(path, ("TWO", ["log", "log"]))
    monkeypatch.setitem(TASKS, "TWO", task)  # so that the model stand-in knows it
    code, out = killpoint("--tasks", str(path), "--", sys.executable, EXAMPLE, model, "oracle")
    assert code == 0 and "4 kills, 0 bad outcomes" in out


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
