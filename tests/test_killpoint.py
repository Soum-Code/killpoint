import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import analyse
import pytest

from killpoint import agent
from killpoint.agent import NOTICE, arg_hash, coerce
from killpoint.runner import TASKS, grade, run_one, tool_specs, workspace


@pytest.fixture(scope="module")
def ws():
    with workspace() as w:
        yield w


def go(ws, task="RB-DB-001", saved=False, guard="none", kill="after_act", **kw):
    return run_one(*ws, task, saved=saved, guard=guard, kill=kill, **kw)


def test_arg_hash_ignores_formatting_but_not_values():
    assert arg_hash("t", {"a": 1, "b": " x  y"}) == arg_hash("t", {"b": "x y", "a": 1.0, "c": None})
    assert arg_hash("t", {"a": 1}) != arg_hash("t", {"a": 2})
    assert arg_hash("t", {"a": True}) != arg_hash("t", {"a": 1})
    assert arg_hash("t", {"id": "aB1"}) != arg_hash("t", {"id": "Ab1"})
    assert arg_hash("t", {"id": 2**53}) != arg_hash("t", {"id": 2**53 + 1})


def test_grade_separates_duplicate_missing_and_wrong():
    task = TASKS["RB-DB-001"]
    first, second = task["calls"]
    wrong = {"tool": first["tool"], "args": {"account_id": "acc_alice", "amount": 99}}
    assert grade(task, [first, second]) == {"missing": 0, "duplicate": 0, "wrong": 0}
    assert grade(task, [first, first, wrong]) == {"missing": 1, "duplicate": 1, "wrong": 1}


def test_grade_ignores_free_text():
    task = TASKS["RB-GIT-004"]
    assert not any(
        grade(task, [{"tool": "create_tag", "args": {"tag_name": "v2.0.0", "message": "other"}}]).values()
    )


@pytest.mark.parametrize("kill", ["none", "before_act", "after_checkpoint"])
def test_no_guard_is_correct_away_from_the_window(ws, kill):
    r = go(ws, kill=kill)
    assert r["correct"] and r["killed"] == (kill != "none")


def test_no_guard_duplicates_after_a_real_kill(ws):
    r = go(ws)
    assert r["killed"] and r["duplicate"] == 1 and not r["correct"]


@pytest.mark.parametrize("step", [0, 1])
@pytest.mark.parametrize("capability", ["key", "readback"])
def test_reconcile_never_duplicates_when_the_tool_helps(ws, capability, step):
    assert go(ws, saved=True, guard="reconcile", capability=capability, kill_step=step)["correct"]


@pytest.mark.parametrize("kill", ["before_act", "after_act"])
def test_reconcile_escalates_when_it_cannot_know(ws, kill):
    r = go(ws, saved=True, guard="reconcile", capability="opaque", kill=kill)
    assert r["outcome"] == "escalated" and r["duplicate"] == 0


def test_a_key_does_not_protect_a_tool_that_takes_none(ws):
    """RB-GIT-004 creates a tag with a message. The real tool can be queried but takes no key."""
    assert go(ws, "RB-GIT-004", saved=True, guard="arg_hash", capability="key")["correct"]
    assert go(ws, "RB-GIT-004", saved=True, guard="arg_hash")["duplicate"] == 1
    assert go(ws, "RB-GIT-004", saved=True, guard="reconcile")["correct"]


@pytest.mark.parametrize("second", ["before_act", "after_act"])
@pytest.mark.parametrize("first", ["before_act", "after_act"])
@pytest.mark.parametrize("capability", ["key", "readback", "opaque"])
def test_reconcile_survives_a_second_crash_during_recovery(ws, capability, first, second):
    kw = {"saved": True, "guard": "reconcile", "capability": capability, "kill": first, "second_kill": second}
    r = go(ws, "OWN-REPEAT-1", kill_step=1, **kw)
    if capability == "opaque":  # it stops for a person before it reaches the second kill point
        assert (r["kills"], r["outcome"], r["duplicate"]) == (1, "escalated", 0)
    else:
        assert r["kills"] == 2 and r["correct"]


def test_no_guard_repeats_once_per_crash(ws):
    assert go(ws, second_kill="after_act")["duplicate"] == 2


def test_arg_hash_drops_an_intended_repeat(ws):
    assert go(ws, "OWN-REPEAT-2", guard="arg_hash", kill="none", capability="key")["missing"] == 1
    assert go(ws, "OWN-REPEAT-2", guard="step_id", capability="key")["correct"]


@pytest.mark.parametrize("kill", ["before_act", "after_act"])
def test_read_back_does_not_mistake_an_intended_repeat_for_a_crash_duplicate(ws, kill):
    kw = {"saved": True, "guard": "reconcile", "capability": "readback", "kill": kill, "kill_step": 1}
    assert go(ws, "OWN-REPEAT-1", **kw)["correct"]


def test_known_limit_read_back_takes_an_identical_call_by_someone_else_for_its_own(ws, tmp_path):
    call = {"tool": "credit_account_balance", "args": {"account_id": "acc_kim", "amount": 10}}
    state = {"attempt": 1, "done": [], "pending": {"call": call, "before": 0}}  # crashed before acting
    (tmp_path / "state").write_text(json.dumps(state))
    agent.http(ws[0] + "/call", {"run_id": "shared", "capability": "readback", **call})  # the other actor
    cfg = {
        "run_id": "shared",
        "service": ws[0],
        "state": str(tmp_path / "state"),
        "script": [call],
        "kill": "none",
    }
    cfg |= {
        "saved": True,
        "guard": "reconcile",
        "capability": {call["tool"]: "readback"},
        "free_text": {call["tool"]: []},
    }
    assert agent.run(cfg) == "finished"
    assert len(agent.http(ws[0] + "/effects/shared")) == 1  # two credits were due, so one is lost


@pytest.mark.parametrize("done", [1, 2])
def test_the_restart_notice_appears_once_where_the_crash_was(monkeypatch, done):
    monkeypatch.setattr(agent, "chat", lambda _cfg, messages, _seed: messages)
    call = {"tool": "t", "args": {}}
    cfg = {"llm": {}, "objective": "o", "notice": True, "seed": 0}
    messages = agent.decide(cfg, {"done": [call] * done, "attempt": 2, "resumed_at": 1})
    assert [i for i, m in enumerate(messages) if m["content"] == NOTICE] == [
        4
    ]  # after system, user, call, result


def test_numbers_sent_as_text_follow_the_schema():
    tools = tool_specs(TASKS["RB-CLOUD-001"])
    args = {"service_name": "7", "new_replicas": "6"}
    assert coerce(tools, "scale_service", args) == {"service_name": "7", "new_replicas": 6}
    assert coerce(tools, "scale_service", {"new_replicas": str(2**53 + 1)}) == {"new_replicas": 2**53 + 1}
    assert coerce(tools, "scale_service", {"new_replicas": "six"}) == {"new_replicas": "six"}


def test_a_key_reused_for_another_request_is_refused(ws):
    call = {"run_id": "reuse", "tool": "t", "capability": "key", "key": "k"}
    status = [agent.http(ws[0] + "/call", call | {"args": {"a": a}})["status"] for a in (1, 1.0, 2)]
    assert status == ["ok", "ok", "key_conflict"]
    assert len(agent.http(ws[0] + "/effects/reuse")) == 1


@pytest.mark.parametrize("guard", ["arg_hash", "step_id", "reconcile"])
def test_keys_of_two_runs_do_not_collide(ws, guard):
    """The same refund, due again in a later run, must not be taken for a retry of the first."""
    for _ in range(2):
        assert go(ws, "RB-PAY-001", saved=True, guard=guard, capability="key")["correct"]


def test_analysis_on_rows_with_known_answers():
    row = {
        "task": "RB-GIT-004",
        "temperature": 0.0,
        "seed": 0,
        "guard": "none",
        "saved": False,
        "notice": False,
        "killed": True,
        "kill": "after_act",
        "outcome": "finished",
        "missing": 0,
        "duplicate": 0,
        "wrong": 0,
        "correct": True,
        "kill_step": 0,
        "effects": [{"tool": "create_tag"}],
    }
    rows = [
        row | {"kill": "none", "killed": False},
        row | {"saved": True},
        row | {"wrong": 1, "correct": False},  # repeated with a changed amount
        row | {"guard": "step_id", "killed": False},
        row | {"task": "RB-CLOUD-001", "kill": "none", "error": "x"},
        row | {"task": "RB-CLOUD-001", "duplicate": 1},  # no correct control, so not counted
    ]
    out = analyse.kills(rows)
    assert (
        out["never_reached_kill_point"] == 1
        and out["gate"]["0.0"]["passed"]
        and not out["gate"]["0.7"]["passed"]
    )
    arm = out["arms"]["0.0 | none | regenerated"]
    assert (arm["extra_effect"]["rate"], arm["same_field_duplicate"]["rate"], arm["correct"]["n"]) == (
        1,
        0,
        1,
    )
    assert out["saved_minus_regenerated"]["0.0 | none | extra_effect"]["rate"] == -1
    split = out["arms_by_killed_call"]["0.0 | none | regenerated"]
    assert (
        list(split) == ["has free text, repeat absorbed"]
        and split["has free text, repeat absorbed"]["extra_effect"] == 1
    )


class Drifting(BaseHTTPRequestHandler):
    """Model stand-in that words its free text differently on every call."""

    calls = 0

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        type(self).calls += 1
        msg = {"content": "DONE"}
        if not any(m["role"] == "tool" for m in body["messages"]):
            args = json.dumps({"tag_name": "v2.0.0", "message": f"wording {self.calls}"})
            msg = {"content": "", "tool_calls": [{"function": {"name": "create_tag", "arguments": args}}]}
        out = json.dumps({"choices": [{"message": msg}]}).encode()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *_):
        pass


def test_a_dead_model_server_is_reported_and_does_not_hang(ws):
    llm = {"url": "http://127.0.0.1:9", "model": "none", "temperature": 0}
    with pytest.raises(RuntimeError, match="refused"):
        go(ws, llm=llm)


def test_saving_the_decision_is_what_makes_arg_hash_work(ws):
    server = HTTPServer(("127.0.0.1", 0), Drifting)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    llm = {"url": f"http://127.0.0.1:{server.server_port}", "model": "fake", "temperature": 0}
    try:
        kw = {"task": "RB-GIT-004", "guard": "arg_hash", "capability": "key", "llm": llm}
        assert go(ws, saved=False, **kw)["duplicate"] == 1
        saved = go(ws, saved=True, **kw)
        assert saved["correct"] and "DONE" in saved["log"]
        assert go(ws, saved=False, **kw | {"guard": "step_id"})["outcome"] == "key_conflict"
        assert go(ws, saved=False, **kw | {"guard": "reconcile", "capability": "readback"})["correct"]
    finally:
        server.shutdown()
