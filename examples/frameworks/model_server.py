"""Stand-in OpenAI-compatible model on 127.0.0.1: returns the expected calls of each task. python model_server.py PORT"""

import json
import sys
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from killpoint.runner import TASKS


class Oracle(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        messages = body["messages"]
        asked = {c["id"] for m in messages for c in m.get("tool_calls") or []}
        if asked - {m["tool_call_id"] for m in messages if m["role"] == "tool"}:
            self.send_error(400, "a tool call has no answer")  # OpenAI refuses this too
            return
        said = [m["content"] for m in messages if m["role"] == "user"]
        calls = next(t["calls"] for t in TASKS.values() if t["objective"] == said[0])
        step = sum(m["role"] == "tool" for m in messages)
        msg, finish = {"role": "assistant", "content": "DONE"}, "stop"
        if step < len(calls):
            tool_calls = [  # new IDs each time, unless asked to act like a provider that reuses them
                {
                    "id": "call_0" if body["model"] == "reused-ids" else f"call_{uuid.uuid4().hex}",
                    "type": "function",
                    "function": {"name": c["tool"], "arguments": json.dumps(c["args"])},
                }
                for c in calls[step : None if body["model"] == "all-at-once" else step + 1]
            ]
            if body["model"] == "all-at-once":  # and one that is cut off, as real models sometimes send
                broken = {"name": calls[step]["tool"], "arguments": '{"a": '}
                tool_calls.append({"id": f"call_{uuid.uuid4().hex}", "type": "function", "function": broken})
            msg, finish = {"role": "assistant", "content": None, "tool_calls": tool_calls}, "tool_calls"
        out = json.dumps(
            {
                "id": f"chatcmpl-{uuid.uuid4().hex}",
                "object": "chat.completion",
                "created": int(time.time()),
                "model": body["model"],
                "choices": [{"index": 0, "message": msg, "finish_reason": finish}],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            }
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer.handle_error = lambda *_: None  # callers get killed, so their connections break
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Oracle).serve_forever()
