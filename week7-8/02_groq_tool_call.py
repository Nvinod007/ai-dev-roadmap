"""
Week 7-8 — 02: One Groq request with tools
Run: python week7-8/02_groq_tool_call.py

Requires GROQ_API_KEY. If tool_calls are empty, try GROQ_MODEL=llama-3.3-70b-versatile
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
            "name": "add_numbers",
            "description": "Add two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                },
                "required": ["a", "b"],
            },
        },
    },
]


def main():
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "What is 17 plus 25? Use the tool."}],
        tools=TOOLS,
        tool_choice="auto",
        max_tokens=200,
    )
    msg = r.choices[0].message
    print("Assistant content:", repr(msg.content))
    print("Tool calls:", msg.tool_calls)
    if msg.tool_calls:
        tc = msg.tool_calls[0]
        args = json.loads(tc.function.arguments)
        print("Parsed arguments:", args)
        if tc.function.name == "add_numbers":
            result = args["a"] + args["b"]
            print("If we ran the tool locally, result would be:", result)


if __name__ == "__main__":
    main()
