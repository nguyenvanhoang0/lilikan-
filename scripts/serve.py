"""Phục vụ bản dựng với CSP của Cloudflare trong bộ thử."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

policy = Path("_headers").read_text().split("Content-Security-Policy: ")[1].strip()


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", policy)
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(Path("404.html").read_bytes())


ThreadingHTTPServer(("127.0.0.1", 4173), Handler).serve_forever()
