"""
Week 7-8 — 08: Capstone — "review" tool + final natural answer
Run: python week7-8/08_agent_review.py "def foo(): pass"
"""

import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_API_BASE", "https://api.groq.com/openai/v1"),
)
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "lint_stub",
            "description": "Run a pretend linter: returns issues for Python snippet.",
            "parameters": {
                "type": "object",
                "properties": {"code": {"type": "string"}},
                "required": ["code"],
            },
        },
    },
]


def lint_stub(code: str) -> str:
    issues = []
    if "pass" in code and len(code) < 30:
        issues.append("Empty body: consider a docstring or raise NotImplementedError")
    return json.dumps({"issues": issues or ["No major stub issues"]})


def main():
    code = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "def foo():\n    pass\n"
    messages = [
        {
            "role": "user",
            "content": f"Review this Python:\n```python\n{code}\n```\nUse the lint tool then summarize.",
        }
    ]
    r = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    msg = r.choices[0].message
    messages.append(msg)
    if msg.tool_calls:
        for tc in msg.tool_calls:
            if tc.function.name == "lint_stub":
                args = json.loads(tc.function.arguments)
                out = lint_stub(args["code"])
                messages.append({"role": "tool", "tool_call_id": tc.id, "content": out})
        r2 = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        print(r2.choices[0].message.content)
    else:
        print(msg.content)


if __name__ == "__main__":
    main()
