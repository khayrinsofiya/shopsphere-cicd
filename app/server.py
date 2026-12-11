"""Minimal web server for the ShopSphere catalogue (python app/server.py)."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from catalogue import list_products

STATIC = Path(__file__).resolve().parent / "static"


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, ctype):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/health":
            self._send(200, b'{"status": "ok"}', "application/json")
        elif url.path == "/api/products":
            q = parse_qs(url.query)
            items = list_products(q.get("category", [None])[0], q.get("in_stock", ["0"])[0] == "1")
            self._send(200, json.dumps({"products": items}).encode(), "application/json")
        elif url.path == "/":
            self._send(200, (STATIC / "index.html").read_bytes(), "text/html; charset=utf-8")
        else:
            self._send(404, b'{"error": "not found"}', "application/json")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8001"))
    print(f"ShopSphere catalogue on http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
