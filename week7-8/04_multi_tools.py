"""
Week 7-8 — 04: Two tools — model picks one
Run: python week7-8/04_multi_tools.py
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
            "name": "fake_weather",
            "description": "Get pretend weather for a city name.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "word_count",
            "description": "Count words in a sentence.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string"}},
                "required": ["text"],
            },
        },
    },
]


def run_tool(name: str, arguments: str) -> str:
    args = json.loads(arguments)
    if name == "fake_weather":
        return f"Sunny, 22°C (fake) in {args['city']}"
    if name == "word_count":
        return str(len(args["text"].split()))
    return "unknown"


def main():
    user_q = "How many words are in: hello world from python"
    messages = [{"role": "user", "content": user_q}]
    r = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )
    msg = r.choices[0].message
    print("First reply tool_calls:", msg.tool_calls)
    if not msg.tool_calls:
        print(msg.content)
        return
    messages.append(msg)
    for tc in msg.tool_calls:
        out = run_tool(tc.function.name, tc.function.arguments)
        messages.append({"role": "tool", "tool_call_id": tc.id, "content": out})
    r2 = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print("Answer:", r2.choices[0].message.content)


if __name__ == "__main__":
    main()
