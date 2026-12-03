"""
Week 9+ — 05: Structured log line (JSON)
Run: python week9-plus/05_logging_json.py
"""

import json
import time

log = {
    "ts": time.time(),
    "level": "info",
    "event": "chat_request",
    "latency_ms": 42,
}
print(json.dumps(log))
