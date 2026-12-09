#!/usr/bin/env python3
"""Local helper for the Crop-o-Matic.

Serves index.html on http://127.0.0.1:8765 and saves the finished slides
straight into a folder (default: ./export next to this file). Listens on the
local machine only. Usage: python3 serve.py [output-folder]
"""
import http.server, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "export")
PORT = 8765
NAME = re.compile(r"^[A-Za-z0-9_\-.]{1,120}\.(jpg|png)$")
HOSTS = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
MAX = 40 * 1024 * 1024


class Handler(http.server.BaseHTTPRequestHandler):
    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _trusted(self):
        # Only our own page may talk to us (blocks other sites and DNS rebinding)
        if self.headers.get("Host") not in HOSTS:
            return False
        origin = self.headers.get("Origin")
        return origin is None or origin.split("://", 1)[-1] in HOSTS

    def do_GET(self):
        if not self._trusted():
            return self._send(403, b"forbidden")
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            with open(os.path.join(HERE, "index.html"), "rb") as f:
                return self._send(200, f.read(), "text/html; charset=utf-8")
        static = {"/favicon.svg": "image/svg+xml", "/og.png": "image/png", "/demo/demo-page.png": "image/png"}
        if path in static:
            fp = os.path.join(HERE, path.lstrip("/"))
            if os.path.isfile(fp):
                with open(fp, "rb") as f:
                    return self._send(200, f.read(), static[path])
        if path == "/ping":
            return self._send(200, json.dumps({"dir": OUT}).encode(), "application/json")
        self._send(404, b"not found")

    def do_POST(self):
        if not self._trusted() or self.headers.get("X-GCJ") != "1":
            return self._send(403, b"forbidden")
        if not self.path.startswith("/save?name="):
            return self._send(404, b"not found")
        from urllib.parse import unquote
        name = unquote(self.path.split("=", 1)[1])
        if not NAME.match(name):
            return self._send(400, b"bad name")
        size = int(self.headers.get("Content-Length") or 0)
        if size <= 0 or size > MAX:
            return self._send(400, b"bad size")
        data = self.rfile.read(size)
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        self._send(200, b"ok")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Crop-o-Matic: http://127.0.0.1:{PORT}/\nSaving to: {OUT}\nClose this window to quit.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
