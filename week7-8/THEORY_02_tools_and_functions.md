# Theory 2: Tools vs Functions (Naming)

**Pairs with:** `01_tool_schema_json.py`

---

## Words you’ll see

- **Function calling** (OpenAI/Groq) — API feature name.  
- **Tool** — same idea in docs; sometimes “tool” = the callable + schema.

**Same concept:** describe a function, model outputs **which function** + **arguments**.

---

## JSON Schema (minimum you need)

- `type`: `"object"`  
- `properties`: each argument `name` → `{ "type": "string" | "number" | ... }`  
- `required`: list of required keys  

The model must fill valid JSON for `arguments`.

---

## 🤔 Q&A

### Q1: “Can the model hallucinate a tool name?”

With `tool_choice="auto"`, it should pick from **your** list. If it breaks, handle **parse errors** and retry (see THEORY_06).

### Q2: “Max tools?”

Many; practical limit is **dozens** for clarity. Too many → worse routing.

---

## Summary

Tools = **named functions + JSON Schema**.  
Next: **API** (`tools=` in chat completion).
