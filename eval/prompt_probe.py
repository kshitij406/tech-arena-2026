"""Measure the prompt JiuwenSwarm sends to the model, without running a model.

Starts a stub OpenAI-compatible server that records each /chat/completions request
and answers "OK". Point JiuwenSwarm at it, run one prompt, then read the report.

    .venv/bin/python eval/prompt_probe.py serve --port 18080 --out eval/runs/probe.jsonl
    # in another shell, with API_BASE=http://127.0.0.1:18080/v1 in the environment:
    scripts/jw.sh jiuwenswarm-process "Reply OK" --timeout 120
    .venv/bin/python eval/prompt_probe.py report eval/runs/probe.jsonl

Token counts use tiktoken cl100k_base: approximate for non-OpenAI models, fine for comparisons.
"""
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def serve(port: int, out: str) -> None:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            # Some clients probe /models.
            body = json.dumps({"object": "list", "data": [{"id": "probe", "object": "model"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            req = json.loads(raw or b"{}")
            with open(out, "a", encoding="utf-8") as f:
                f.write(json.dumps({"path": self.path, "request": req}) + "\n")
            model = req.get("model", "probe")
            if req.get("stream"):
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                chunk = {"id": "p", "object": "chat.completion.chunk", "created": int(time.time()), "model": model,
                         "choices": [{"index": 0, "delta": {"role": "assistant", "content": "OK"}, "finish_reason": None}]}
                done = dict(chunk, choices=[{"index": 0, "delta": {}, "finish_reason": "stop"}],
                            usage={"prompt_tokens": 0, "completion_tokens": 1, "total_tokens": 1})
                for c in (chunk, done):
                    self.wfile.write(f"data: {json.dumps(c)}\n\n".encode())
                self.wfile.write(b"data: [DONE]\n\n")
            else:
                body = json.dumps({"id": "p", "object": "chat.completion", "created": int(time.time()), "model": model,
                                   "choices": [{"index": 0, "message": {"role": "assistant", "content": "OK"},
                                                "finish_reason": "stop"}],
                                   "usage": {"prompt_tokens": 0, "completion_tokens": 1, "total_tokens": 1}}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        def log_message(self, *args):
            pass

    print(f"probe listening on 127.0.0.1:{port}, writing {out}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


def report(path: str) -> None:
    import tiktoken

    enc = tiktoken.get_encoding("cl100k_base")
    n = lambda s: len(enc.encode(s))
    for i, line in enumerate(open(path, encoding="utf-8")):
        req = json.loads(line)["request"]
        if "messages" not in req:
            continue
        msgs = req["messages"]
        tools = req.get("tools") or []
        by_role = {}
        for m in msgs:
            c = m.get("content")
            text = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)
            by_role[m["role"]] = by_role.get(m["role"], 0) + n(text or "")
        tool_tokens = n(json.dumps(tools, ensure_ascii=False))
        total = sum(by_role.values()) + tool_tokens
        names = [t.get("function", {}).get("name", "?") for t in tools]
        print(f"request {i}: ~{total} tokens | messages {by_role} | {len(tools)} tools ~{tool_tokens} tokens")
        print(f"  tools: {', '.join(names)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("--port", type=int, default=18080)
    s.add_argument("--out", default="eval/runs/probe.jsonl")
    r = sub.add_parser("report")
    r.add_argument("path")
    a = ap.parse_args()
    serve(a.port, a.out) if a.cmd == "serve" else report(a.path)
