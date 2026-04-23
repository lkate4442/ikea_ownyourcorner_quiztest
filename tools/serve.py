"""Minimal static dev server. Serves the project root on http://127.0.0.1:PORT.

Usage: python3 tools/serve.py [port]  (default 5500)
"""
import os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5500
Handler = partial(SimpleHTTPRequestHandler, directory=ROOT)
with ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as httpd:
    print(f"serving {ROOT} on http://127.0.0.1:{PORT}")
    httpd.serve_forever()
