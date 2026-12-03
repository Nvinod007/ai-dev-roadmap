"""
Week 7-8 — 03: Full tool loop: model → execute → model
Run: python week7-8/03_agent_loop.py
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
            "name": "multiply",
            "description": "Multiply two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "x": {"type": "number"},
                    "y": {"type": "number"},
                },
                "required": ["x", "y"],
            },
        },
    },
]


def run_tool(name: str, arguments: str) -> str:
    args = json.loads(arguments)
    if name == "multiply":
        return str(args["x"] * args["y"])
    return json.dumps({"error": "unknown tool"})


def main():
    messages = [{"role": "user", "content": "What is 12 times 8? Use the tool."}]
    r = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )
    msg = r.choices[0].message
    messages.append(msg)

    if not msg.tool_calls:
        print("No tool calls; model said:", msg.content)
        return

    for tc in msg.tool_calls:
        out = run_tool(tc.function.name, tc.function.arguments)
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tc.id,
                "content": out,
            }
        )

    r2 = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print("Final answer:\n", r2.choices[0].message.content)


if __name__ == "__main__":
    main()
