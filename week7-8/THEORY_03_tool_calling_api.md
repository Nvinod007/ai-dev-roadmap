# Theory 3: Tool Calling in the API

**Pairs with:** `02_groq_tool_call.py`

---

## Request shape (conceptual)

- `messages` — same as chat.  
- `tools` — list of `{ "type": "function", "function": { "name", "description", "parameters" } }`.  
- `tool_choice` — `"auto"` (model decides) or force a tool (advanced).

---

## Response shape

- `message.content` may be **empty** if the model wants tools.  
- `message.tool_calls` — list of `{ id, function: { name, arguments } }`.  
- `arguments` is a **string** of JSON — **parse** with `json.loads`.

---

## 🤔 Q&A

### Q1: “One round or many?”

Often **two+ rounds**: (1) model requests tool, (2) you append `role: "tool"` messages with results, (3) model writes final answer.

### Q2: “Groq model?”

Use a model that supports tools (e.g. **Llama 3.3 70B** on Groq). Smaller models may be flaky — check Groq docs.

---

## Summary

API: `tools` + parse `tool_calls` + send results back.  
Next: **agent loop** (THEORY_04).
