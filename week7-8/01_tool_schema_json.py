"""
Week 7-8 — 01: Tool definitions as JSON (no API call)
Run: python week7-8/01_tool_schema_json.py

Read THEORY_01 and THEORY_02 first.
"""

import json

# What you pass to Groq/OpenAI as `tools=` — list of tool objects
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add_numbers",
            "description": "Add two numbers and return the sum.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number"},
                    "b": {"type": "number", "description": "Second number"},
                },
                "required": ["a", "b"],
            },
        },
    },
]

if __name__ == "__main__":
    print("Example tools payload (pretty-printed):\n")
    print(json.dumps(TOOLS, indent=2))
    print("\nThe model uses `name`, `description`, and `parameters` to decide when and how to call.")
