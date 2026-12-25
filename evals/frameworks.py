"""Crash-test one agent per framework. The model is a stand-in with fixed answers, so failures come from the framework's resume.

Usage: uv run --group frameworks python evals/frameworks.py NAME [workers [--deep]]      NAME is a key of RUNS
"""

import subprocess
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).parents[1]
AGENTS = ROOT / "examples" / "frameworks"
sys.path.insert(0, str(AGENTS))
from model_server import Oracle

RUNS = {
    "langgraph-plain": ["langgraph_agent.py", "plain", "async"],  # async is LangGraph's default
    "langgraph-plain-sync": ["langgraph_agent.py", "plain", "sync"],
    "langgraph-plain-slow-disk": ["../../evals/langgraph_slow_save.py", "plain", "async"],
    "langgraph-plain-sync-slow-disk": ["../../evals/langgraph_slow_save.py", "plain", "sync"],
    "langgraph-careful": ["langgraph_agent.py", "careful", "sync"],
    "langgraph-careful-reused-ids": [
        "langgraph_agent.py",
        "careful",
        "sync",
    ],  # the model repeats its call IDs
    "langgraph-careful-all-at-once": [
        "langgraph_agent.py",
        "careful",
        "sync",
    ],  # the model asks for all calls in one reply
    "openai-agents-plain": ["openai_agents_agent.py", "plain"],
    "openai-agents-careful": ["openai_agents_agent.py", "careful"],
    "pydantic-dbos-plain": ["pydantic_dbos_agent.py", "plain"],
    "pydantic-dbos-careful": ["pydantic_dbos_agent.py", "careful"],
}


def main(name: str, workers: str = "4", *flags: str) -> None:
    agent, *options = RUNS[name]
    ThreadingHTTPServer.handle_error = lambda *_: None  # agents get killed, so their connections break
    server = ThreadingHTTPServer(("127.0.0.1", 0), Oracle)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    model = [
        f"http://127.0.0.1:{server.server_port}/v1",
        next((m for m in ("reused-ids", "all-at-once") if name.endswith(m)), "oracle"),
    ]
    command = [sys.executable, "-m", "killpoint.check", "--workers", workers, *flags, "--"]
    command += [sys.executable, str(AGENTS / agent), *options, *model]
    p = subprocess.run(command, check=False, stdout=subprocess.PIPE, text=True)
    print(p.stdout)
    summary = p.stdout[p.stdout.rindex(" tasks done without a crash") :].split("\n", 1)[1]
    done = p.stdout[: p.stdout.rindex(" tasks done without a crash")].rsplit("\n", 1)[1]
    out = ROOT / "results" / "frameworks" / f"{name}{'-deep' if flags else ''}.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text(
        f"{done} tasks done without a crash\n{summary}exit code {p.returncode}\n", "utf-8", newline="\n"
    )


if __name__ == "__main__":
    main(*sys.argv[1:])
