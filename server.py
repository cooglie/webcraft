#!/usr/bin/env python3
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

if __name__ == "__main__":
    print("WEBCRAFT läuft auf http://localhost:6004")
    print("Im WLAN: http://IP-DES-MACS:6004")
    ThreadingHTTPServer(("0.0.0.0", 6004), Handler).serve_forever()
