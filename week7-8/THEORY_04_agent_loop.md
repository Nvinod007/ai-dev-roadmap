# Theory 4: The Agent Loop

**Pairs with:** `03_agent_loop.py`

---

## Loop (simplest)

1. User message in `messages`.  
2. **LLM** → maybe `tool_calls`.  
3. If tools: **execute** each, append `{"role": "tool", "tool_call_id": id, "content": result}`.  
4. **LLM** again with updated `messages`.  
5. Repeat until **no** tool_calls → return **assistant** text.

---

## Roles you append

- `assistant` — with `tool_calls` from API (keep as returned).  
- `tool` — one per tool result (OpenAI-compatible format).

---

## 🤔 Q&A

### Q1: “Infinite loop?”

Cap **max iterations** (e.g. 5). If exceeded → error message to user.

### Q2: “Parallel tool calls?”

Model may request **multiple** tools in one turn; run all, append all tool messages, call LLM once.

---

## Summary

Loop = **model → tools → model → … → final text**.  
Next: **multiple tools** (THEORY_05).
