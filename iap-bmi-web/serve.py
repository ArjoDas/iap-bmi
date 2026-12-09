"""
Static file server for the IAP BMI page. Serves ./public only.
Contains no BMI logic -- that lives entirely in public/index.html.

Usage: python3 serve.py [port] [bind_wait_seconds]
  bind_wait_seconds: keep retrying the port this long if it is busy
  (used for a near-zero-downtime switch-over; default 0 = fail fast).
"""

import errno
import os
import sys
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from socketserver import TCPServer

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")


class Handler(SimpleHTTPRequestHandler):
    def list_directory(self, path):  # never show folder listings
        self.send_error(404)
        return None

    def end_headers(self):  # browsers re-check for updates (cheap 304 if unchanged)
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):  # skip the reverse-DNS lookup HTTPServer does on bind
        TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8090
    deadline = time.monotonic() + (float(sys.argv[2]) if len(sys.argv) > 2 else 0)
    while True:
        try:
            httpd = Server(("0.0.0.0", port), partial(Handler, directory=ROOT))
            break
        except OSError as e:
            if e.errno != errno.EADDRINUSE or time.monotonic() > deadline:
                raise
            time.sleep(0.005)
    print(f"Serving {ROOT} on http://0.0.0.0:{port}/", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
