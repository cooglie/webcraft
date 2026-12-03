#!/usr/bin/env python3
"""WEBCRAFT self-hosted web server. No third-party Python packages required."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
import os
import socket

ROOT = Path(__file__).resolve().parent
HOST = os.environ.get("WEBCRAFT_HOST", "0.0.0.0")
PORT = int(os.environ.get("WEBCRAFT_PORT", "6004"))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        return "IP-DES-HOSTS"
    finally:
        s.close()

if __name__ == "__main__":
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError as exc:
        raise SystemExit(f"WEBCRAFT kann Port {PORT} nicht öffnen: {exc}")
    print("\nWEBCRAFT – eigener Server")
    print(f"Nur auf diesem Gerät: http://localhost:{PORT}")
    if HOST in ("0.0.0.0", "::"):
        print(f"Im lokalen Netzwerk: http://{lan_ip()}:{PORT}")
    print("Server beenden: Ctrl+C\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nWEBCRAFT wird beendet …")
    finally:
        server.server_close()
