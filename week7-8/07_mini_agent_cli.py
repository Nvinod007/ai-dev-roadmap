"""
Week 7-8 — 07: Mini interactive agent (math tools, max 3 turns)
Run: python week7-8/07_mini_agent_cli.py
"""

import json
import os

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
            "name": "add",
            "description": "Add a and b.",
            "parameters": {
                "type": "object",
                "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                "required": ["a", "b"],
            },
        },
    },
]


def exec_tool(name: str, arguments: str) -> str:
    args = json.loads(arguments)
    if name == "add":
        return str(args["a"] + args["b"])
    return "unknown tool"


def run_agent(user_text: str, max_rounds: int = 3) -> str:
    messages = [{"role": "user", "content": user_text}]
    for _ in range(max_rounds):
        r = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        msg = r.choices[0].message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content or ""
        for tc in msg.tool_calls:
            out = exec_tool(tc.function.name, tc.function.arguments)
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": out})
    return "Stopped: max tool rounds."


def main():
    print("Mini agent — type a math question (e.g. 'what is 3+9'), or 'quit'.\n")
    while True:
        q = input("You: ").strip()
        if q.lower() in ("quit", "exit", "q"):
            break
        if not q:
            continue
        print("Agent:", run_agent(q))


if __name__ == "__main__":
    main()
