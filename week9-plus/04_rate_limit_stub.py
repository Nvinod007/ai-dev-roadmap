"""
Week 9+ — 04: In-memory rate limit (per process, demo only)
Run: python week9-plus/04_rate_limit_stub.py
"""

import time
from collections import deque

MAX_PER_MINUTE = 5
_window: deque[float] = deque()


def allow_request() -> bool:
    now = time.time()
    while _window and now - _window[0] > 60:
        _window.popleft()
    if len(_window) >= MAX_PER_MINUTE:
        return False
    _window.append(now)
    return True


if __name__ == "__main__":
    for i in range(8):
        ok = allow_request()
        print(f"request {i+1}: {'ok' if ok else 'blocked'}")
        time.sleep(0.1)
    print("In production use Redis + user id for distributed limits.")
