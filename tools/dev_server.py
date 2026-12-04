"""Dev-Server für die Arbeit an der App: wie `python3 -m http.server`,
aber mit Cache-Control: no-store – nach F5 ist IMMER der aktuelle Stand da.
Aufruf: python3 tools/dev_server.py <port> <verzeichnis>"""
import sys
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler


class OhneCache(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):  # ruhiges Log
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    verzeichnis = sys.argv[2] if len(sys.argv) > 2 else "."
    server = ThreadingHTTPServer(("127.0.0.1", port), partial(OhneCache, directory=verzeichnis))
    print(f"Dev-Server ohne Cache auf http://localhost:{port} ({verzeichnis})")
    server.serve_forever()
