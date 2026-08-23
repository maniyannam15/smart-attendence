"""Minimal Vercel API entry point for the Smart Attendance project."""

import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):
    """Return a health response for the deployed service."""

    def do_GET(self) -> None:
        """Respond to GET requests with service status information."""
        payload = {
            "name": "Smart Attendance System",
            "status": "online",
            "message": "The desktop application runs locally with Tkinter and webcam access.",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        body = json.dumps(payload).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
