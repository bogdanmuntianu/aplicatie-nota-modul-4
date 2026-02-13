#!/usr/bin/env python3
"""
Server for Gravity Platformer game.
Run with: python3 server.py

Then open http://localhost:8000 in your browser
"""

import json
import http.server
import socketserver
from pathlib import Path

PORT = 8000

class GameRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Serve game_demo.html as default
        if self.path == "/" or self.path == "/index.html":
            self.path = "/game_demo.html"
        return super().do_GET()

    def log_message(self, format, *args):
        print(f"[{self.client_address[0]}] {format % args}")

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), GameRequestHandler) as httpd:
        print(f"🎮 Gravity Platformer Web Server")
        print(f"📍 Open your browser at: http://localhost:{PORT}")
        print(f"Press Ctrl+C to stop the server")
        print()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n✅ Server stopped.")
