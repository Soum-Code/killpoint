"""The LangGraph agent with a slow disk: each checkpoint takes a second to write. Same arguments as langgraph_agent.py."""

import runpy
import sys
import time
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

put = SqliteSaver.put


def slow_put(*args, **kwargs):
    time.sleep(1)
    return put(*args, **kwargs)


SqliteSaver.put = slow_put
agents = Path(__file__).parents[1] / "examples" / "frameworks"
sys.argv[0] = str(agents / "langgraph_agent.py")
runpy.run_path(sys.argv[0], run_name="__main__")
