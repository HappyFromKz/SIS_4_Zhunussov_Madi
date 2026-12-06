"""
target.py - small local server for SIS 4 (load testing practice).
Based on the Week 12 practice target, with my changes:
  * WORKERS 5 -> 10 (bigger "connection pool")
  * three endpoints with different cost; /search is deliberately slow

Run it:   python target.py
Listens on http://127.0.0.1:8000  (local only - never test a system you do not own)
"""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORKERS = 10                 # requests processed at once (the pool size)

# processing time per endpoint, seconds
COST = {
    "list":   0.05,          # GET /items
    "detail": 0.03,          # GET /items/<id>
    "search": 0.20,          # GET /search?q=...  (deliberately slow)
}

gate = threading.Semaphore(WORKERS)


def route(path: str):
    if path.startswith("/search"):
        return "search"
    if path.startswith("/items/"):
        return "detail"
    if path.startswith("/items"):
        return "list"
    return None


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        kind = route(self.path)
        if kind is None:
            self._send(404, {"error": "not found"})
            return
        with gate:                       # only WORKERS requests get through at a time
            time.sleep(COST[kind])
            self._send(200, {"ok": True, "endpoint": kind, "path": self.path})

    def _send(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("listening on http://127.0.0.1:8000")
    print(f"WORKERS={WORKERS}, COST={COST}")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
