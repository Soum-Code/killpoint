"""Tool service. Runs in its own process, so its effect ledger survives the agent being killed."""

import json
import os
import sqlite3
import threading
from typing import Any, Literal

from fastapi import FastAPI
from pydantic import BaseModel

from killpoint.agent import arg_hash

Capability = Literal["key", "readback", "opaque"]


class Call(BaseModel):
    run_id: str
    tool: str
    args: dict[str, Any]
    capability: Capability
    key: str | None = None


def create_app(path: str) -> FastAPI:
    db = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute(
        "CREATE TABLE IF NOT EXISTS effects "
        "(id INTEGER PRIMARY KEY, run_id TEXT NOT NULL, tool TEXT NOT NULL, args TEXT NOT NULL, key TEXT, "
        "UNIQUE (run_id, key))"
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
            tool, args = db.execute(
                "SELECT tool, args FROM effects WHERE run_id = ? AND key = ?", (c.run_id, key)
            ).fetchone()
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

    return app


def app() -> FastAPI:
    return create_app(os.environ["KILLPOINT_DB"])
