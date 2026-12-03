# Week 7–8: Agents & Copilots

**Tools, function calling, and simple agent loops** — same learning style as `week5-6`: read theory, then run code.

---

## Map: theory → practice

| # | Theory | Practice | You learn |
|---|--------|----------|-----------|
| 1 | [THEORY_01_agents_intro.md](THEORY_01_agents_intro.md) | `01_tool_schema_json.py` | Agent vs chatbot; what a “tool” is |
| 2 | [THEORY_02_tools_and_functions.md](THEORY_02_tools_and_functions.md) | `01_tool_schema_json.py` | JSON Schema, `name`, `parameters` |
| 3 | [THEORY_03_tool_calling_api.md](THEORY_03_tool_calling_api.md) | `02_groq_tool_call.py` | Groq + `tools=`; model picks a function |
| 4 | [THEORY_04_agent_loop.md](THEORY_04_agent_loop.md) | `03_agent_loop.py` | Call tool → feed result → answer |
| 5 | [THEORY_05_multi_tool.md](THEORY_05_multi_tool.md) | `04_multi_tools.py` | Several tools; routing |
| 6 | [THEORY_06_guardrails_errors.md](THEORY_06_guardrails_errors.md) | `05_tool_errors.py` | Bad args, timeouts, user messaging |
| 7 | [THEORY_07_copilot_patterns.md](THEORY_07_copilot_patterns.md) | `06_copilot_stub.py` | IDE-style: context + tools (stub) |
| 8 | [THEORY_08_agents_limits.md](THEORY_08_agents_limits.md) | `07_mini_agent_cli.py`, `08_agent_review.py` | Limits; review capstone |

**Read-only:** [THEORY_09_agents_extra.md](THEORY_09_agents_extra.md) — frameworks, multi-agent, extras.

---

## Suggested pace

| Week | Files |
|------|--------|
| **7** | THEORY 01–04 + `01`–`04` |
| **8** | THEORY 05–09 + `05`–`08` |

---

## Run

```bash
pip install -r requirements.txt
# .env: GROQ_API_KEY
python week7-8/01_tool_schema_json.py
# … through 08
```

If tool calling fails on a small model, try `GROQ_MODEL=llama-3.3-70b-versatile` in `.env`.
