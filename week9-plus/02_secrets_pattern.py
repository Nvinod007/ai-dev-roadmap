"""
Week 9+ — 02: Load secrets from env (never hardcode)
Run: python week9-plus/02_secrets_pattern.py
"""

import os

from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GROQ_API_KEY")
if key:
    print("GROQ_API_KEY is set (length:", len(key), ")")
else:
    print("GROQ_API_KEY missing — add to .env for real calls.")

print("Pattern: os.getenv('SECRET_NAME') — same in FastAPI route handlers.")
