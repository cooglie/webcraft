#!/usr/bin/env python3
"""Startet den selbst gehosteten WEBCRAFT-Webserver."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import socket

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR / "Website"
HOST = "0.0.0.0"
PORT = 6004

if not WEB_DIR.is_dir():
    raise SystemExit(f"Website-Ordner fehlt: {WEB_DIR}")

class WebcraftHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

def get_lan_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "IP-DES-SERVERS"
    finally:
        sock.close()

if __name__ == "__main__":
    try:
        httpd = ThreadingHTTPServer((HOST, PORT), WebcraftHandler)
    except OSError as error:
        raise SystemExit(f"Port {PORT} kann nicht gestartet werden: {error}")

    print("\n=== WEBCRAFT SELF-HOST ===")
    print(f"Auf diesem Gerät: http://localhost:{PORT}")
    print(f"Im WLAN:          http://{get_lan_ip()}:{PORT}")
    print(f"Website-Dateien:  {WEB_DIR}")
    print("Beenden mit Ctrl+C\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nWEBCRAFT wird beendet.")
    finally:
        httpd.server_close()
