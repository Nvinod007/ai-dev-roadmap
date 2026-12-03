"""
Week 7-8 — 06: Copilot-style: file snippet + instruction (no tools, context demo)
Run: python week7-8/06_copilot_stub.py

Real copilots add tools + streaming; here we show *rich context* only.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_API_BASE", "https://api.groq.com/openai/v1"),
)
MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

BASE = Path(__file__).resolve().parent
CODE = (BASE / "data" / "sample_code.py").read_text(encoding="utf-8")


def main():
    messages = [
        {
            "role": "system",
            "content": "You are a coding assistant. Be concise.",
        },
        {
            "role": "user",
            "content": f"File: sample_code.py\n```python\n{CODE}\n```\n\nSuggest one small improvement.",
        },
    ]
    r = client.chat.completions.create(model=MODEL, messages=messages, max_tokens=200)
    print(r.choices[0].message.content)


if __name__ == "__main__":
    main()
