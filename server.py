#!/usr/bin/env python3
"""Simple HTTP server. Serves static files + /api/vendors for vendor auto-discovery."""
import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8765


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/vendors":
            vendors_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendors")
            try:
                files = sorted(f for f in os.listdir(vendors_dir) if f.endswith(".json"))
            except FileNotFoundError:
                files = []
            body = json.dumps(files).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()

    def log_message(self, fmt, *args):
        print(f"  {self.address_string()} {fmt % args}")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print(f"IDS Vendor Comparison server running at http://localhost:{PORT}")
    print("Press Ctrl+C to stop.\n")
    HTTPServer(("", PORT), Handler).serve_forever()
