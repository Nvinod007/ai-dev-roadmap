"""
Week 9+ — 08: Smoke test /health (start llm_proxy first)
Run proxy: cd week9-plus && uvicorn llm_proxy:app --port 8000
Then: python week9-plus/08_smoke_test.py
"""

import sys

try:
    import requests
except ImportError:
    print("pip install requests")
    sys.exit(1)


def main():
    r = requests.get("http://127.0.0.1:8000/health", timeout=2)
    print("status:", r.status_code, r.json())


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Failed:", e)
        print("Start the server: cd week9-plus && uvicorn llm_proxy:app --port 8000")
