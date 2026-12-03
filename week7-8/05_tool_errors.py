"""
Week 7-8 — 05: Safe tool execution (errors → string back to model)
Run: python week7-8/05_tool_errors.py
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
            "name": "divide",
            "description": "Divide a by b.",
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


def safe_divide(arguments: str) -> str:
    try:
        args = json.loads(arguments)
        a, b = args["a"], args["b"]
        if b == 0:
            return "Error: division by zero"
        return str(a / b)
    except Exception as e:
        return f"Error: {e}"


def main():
    messages = [{"role": "user", "content": "What is 10 divided by 0? Use the tool."}]
    r = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
    )
    msg = r.choices[0].message
    messages.append(msg)
    if not msg.tool_calls:
        print(msg.content)
        return
    tc = msg.tool_calls[0]
    result = safe_divide(tc.function.arguments)
    print("Tool raw result string:", result)
    messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})
    r2 = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print("Model after error:", r2.choices[0].message.content)


if __name__ == "__main__":
    main()
