#!/usr/bin/env python3
"""Local preview. GitHub Pages never runs this; it serves the static files as they are.

    cd tools/review && npm install && npm run build
    python3 tools/preview_server.py
    open http://127.0.0.1:8765/?review=1

With ?review=1 the homepage response includes the Agentation toolbar and a slightly
wider Content-Security-Policy, because that toolbar injects its own stylesheet.
Every other URL is the same as `python3 -m http.server`.
The committed index.html, app.js and style.css do not reference Agentation.
"""
import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "review", "agentation.js")
PORT = 8765

CSP = (
    "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data: blob:; font-src 'self'; "
    "connect-src 'self' http://127.0.0.1:* http://localhost:*; "
    "manifest-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'"
)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html") and parse_qs(parsed.query).get("review") == ["1"]:
            self._review_page()
            return
        super().do_GET()

    def _review_page(self):
        if not os.path.isfile(BUNDLE):
            msg = ("Agentation bundle is not built.\n"
                   "From the repo: cd tools/review && npm install && npm run build\n")
            data = msg.encode("utf-8")
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
        html = html.replace(
            '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'; style-src \'self\'; img-src \'self\' data: blob:; font-src \'self\'; connect-src \'self\'; manifest-src \'self\'; worker-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'none\'">',
            f'<meta http-equiv="Content-Security-Policy" content="{CSP}">',
            1,
        )
        html = html.replace("</body>", '<script src="review/agentation.js"></script>\n</body>', 1)
        data = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    os.chdir(ROOT)
    print(f"preview on http://127.0.0.1:{PORT}/   review toolbar: http://127.0.0.1:{PORT}/?review=1")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
