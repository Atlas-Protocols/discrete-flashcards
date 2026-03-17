#!/usr/bin/env python3
"""Discrete Structures Flashcard Server — port 4200"""
import http.server, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
handler = http.server.SimpleHTTPRequestHandler
handler.log_message = lambda *a: None  # silent
print("🔥 Flashcard app → http://localhost:4200")
http.server.HTTPServer(("", 4200), handler).serve_forever()
