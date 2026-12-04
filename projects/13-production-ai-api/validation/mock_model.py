"""A stand-in for a model provider with an OpenAI-style chat endpoint. Standard library only.

Usage:  python validation/mock_model.py --port 9001
POST /v1/chat/completions   {"model": "...", "messages": [...], "stream": false}
POST /admin                 {"mode": "ok" | "slow" | "down" | "limit" | "garbage", "delay": 0.2}   changes the behaviour at run time
GET  /admin                 number of calls since the start and the current mode
"""
import argparse
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STATE = {"mode": "ok", "delay": 0.2, "calls": 0}
LOCK = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def send_json(self, status, body, **headers):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        for key, value in headers.items():
            self.send_header(key.replace("_", "-"), value)
        self.end_headers()
        try:
            self.wfile.write(data)
        except OSError:
            pass  # the client has stopped waiting

    def do_GET(self):
        self.send_json(200, STATE)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if self.path == "/admin":
            STATE.update({k: v for k, v in body.items() if k in STATE})
            return self.send_json(200, STATE)
        with LOCK:
            STATE["calls"] += 1
        mode = STATE["mode"]
        if mode == "down":
            return self.send_json(503, {"error": {"message": "overloaded"}})
        if mode == "limit":
            return self.send_json(429, {"error": {"message": "rate limit"}}, Retry_After="1")
        time.sleep(30 if mode == "slow" else STATE["delay"])
        question = body["messages"][-1]["content"]
        words = len(question.split())
        text = "{not json" if mode == "garbage" else json.dumps({"summary": " ".join(question.split()[:8]), "sentiment": "neutral", "words": words})
        usage = {"prompt_tokens": sum(len(m["content"].split()) for m in body["messages"]), "completion_tokens": len(text.split())}
        if not body.get("stream"):
            return self.send_json(200, {"model": body.get("model"), "choices": [{"finish_reason": "stop", "message": {"role": "assistant", "content": text}}], "usage": usage})
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Connection", "close")
        self.end_headers()
        try:
            for word in text.split(" "):
                self.wfile.write(f"data: {json.dumps({'choices': [{'delta': {'content': word + ' '}}]})}\n\n".encode())
                self.wfile.flush()
                time.sleep(0.03)
            self.wfile.write(b"data: [DONE]\n\n")
        except OSError:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--port", type=int, default=9001)
    args = parser.parse_args()
    print(f"mock model on http://127.0.0.1:{args.port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
