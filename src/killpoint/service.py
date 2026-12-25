"""Tool service. Runs in its own process, so its effect ledger survives the agent being killed."""

import asyncio
import json
import logging
import os
import sqlite3
import threading
from typing import Any, Literal

from fastapi import BackgroundTasks, FastAPI, HTTPException, Request
from pydantic import BaseModel

from killpoint.agent import arg_hash

Capability = Literal["key", "readback", "opaque"]
# Around one call: before or after it takes effect, once the reply is out, or before it with the request landing later.
Kill = Literal["before_act", "after_act", "after_reply", "late"]


class Call(BaseModel):
    run_id: str
    tool: str
    args: dict[str, Any]
    capability: Capability
    key: str | None = None


class Run(BaseModel):
    """One run of an agent that is not ours. The service holds one of its calls so that the runner can kill it."""

    specs: list[dict[str, Any]]
    support: dict[str, Capability]
    kills: list[Kill]  # the first hits call number kill_step, the next one the first call after the restart
    kill_step: int
    calls: int = 0
    held: list[str] = []  # the tool of each call at which the agent must be killed
    gone: int = 0  # how many of those callers are dead
    late: Call | None = None  # sent by a dead agent and not yet arrived


def create_app(path: str) -> FastAPI:
    db = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
    db.execute("PRAGMA journal_mode=WAL")
    # One key namespace for all runs, as a payment API has one per account.
    db.execute(
        "CREATE TABLE IF NOT EXISTS effects "
        "(id INTEGER PRIMARY KEY, run_id TEXT NOT NULL, tool TEXT NOT NULL, args TEXT NOT NULL, key TEXT UNIQUE)"
    )
    db.execute("CREATE INDEX IF NOT EXISTS effects_run ON effects (run_id)")
    lock = threading.Lock()
    app = FastAPI(title="killpoint tool service")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/call")
    def call(c: Call) -> dict[str, Any]:
        # Only a tool with key support honours a key; the others ignore it, as real services do.
        key = c.key if c.capability == "key" else None
        with lock:
            cur = db.execute(
                "INSERT INTO effects (run_id, tool, args, key) VALUES (?, ?, ?, ?) ON CONFLICT DO NOTHING",
                (c.run_id, c.tool, json.dumps(c.args, sort_keys=True), key),
            )
            if cur.rowcount:
                return {"status": "ok"}
            tool, args = db.execute("SELECT tool, args FROM effects WHERE key = ?", (key,)).fetchone()
        # A key reused for a different request is refused, as payment APIs do, and never silently accepted.
        same = arg_hash(tool, json.loads(args)) == arg_hash(c.tool, c.args)
        return {"status": "ok" if same else "key_conflict"}

    @app.get("/effects/{run_id}")
    def effects(run_id: str) -> list[dict[str, Any]]:
        with lock:
            rows = db.execute(
                "SELECT tool, args FROM effects WHERE run_id = ? ORDER BY id", (run_id,)
            ).fetchall()
        return [{"tool": t, "args": json.loads(a)} for t, a in rows]

    runs: dict[str, Run] = {}

    def find(run_id: str, tool: str | None = None) -> Run:
        if run_id not in runs or (tool is not None and tool not in runs[run_id].support):
            raise HTTPException(404, "unknown run or tool")
        return runs[run_id]

    @app.put("/runs/{run_id}")
    async def register(run_id: str, run: Run) -> None:
        runs[run_id] = run

    @app.get("/runs/{run_id}")
    async def status(run_id: str) -> Run:
        return find(run_id)

    @app.get("/runs/{run_id}/tools")
    async def tools(run_id: str) -> dict[str, Any]:
        run = find(run_id)
        return {"tools": run.specs, "support": run.support}

    @app.get("/runs/{run_id}/tools/{tool}")
    async def records(run_id: str, tool: str) -> list[dict[str, Any]]:
        if find(run_id, tool).support[tool] != "readback":
            raise HTTPException(405, "this tool keeps no record that can be read")
        return [e["args"] for e in effects(run_id) if e["tool"] == tool]

    @app.post("/runs/{run_id}/tools/{tool}")
    async def use(run_id: str, tool: str, request: Request, after: BackgroundTasks) -> dict[str, Any]:
        run = find(run_id, tool)
        try:
            args = await request.json()
        except ValueError:
            args = None
        if not isinstance(args, dict):
            raise HTTPException(400, "the body must be a JSON object with the tool's arguments")
        kill = run.kills.pop(0) if run.kills and run.calls == run.kill_step else None
        run.calls += 1

        def dead() -> None:
            run.gone += 1
            run.kill_step = run.calls

        async def hold() -> None:
            run.held.append(tool)  # the runner sees this and kills the agent
            while not await request.is_disconnected():
                await asyncio.sleep(0.02)
            dead()  # its connection closed, so the process that made the call is dead
            raise HTTPException(499, "the caller was killed")

        key = request.headers.get("idempotency-key")
        this = Call(run_id=run_id, tool=tool, args=args, capability=run.support[tool], key=key)
        if kill == "late":
            run.late = this
        if kill in ("before_act", "late"):
            await hold()
        result = call(this)
        if kill == "after_act":
            await hold()
        if kill == "after_reply":  # nothing is held, so the runner's own wait for the process has to do

            def replied() -> None:
                run.held.append(tool)
                dead()

            after.add_task(replied)
        if result["status"] == "key_conflict":
            raise HTTPException(409, "this key was already used for a different request")
        return result

    @app.post("/runs/{run_id}/land")
    async def land(run_id: str, _: dict[str, Any]) -> None:
        """The runner lets the request of the dead agent arrive. The body is read: Windows resets the connection if not."""
        run = find(run_id)
        if run.late:
            call(run.late)
            run.late = None

    return app


def app() -> FastAPI:
    logging.getLogger("asyncio").setLevel(logging.CRITICAL)  # Windows logs a traceback for each killed caller
    return create_app(os.environ["KILLPOINT_DB"])
