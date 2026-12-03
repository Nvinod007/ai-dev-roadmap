# Theory 1: What Is an “Agent”? (Layman)

**Pairs with:** `01_tool_schema_json.py`

---

## Chatbot vs agent

| Chatbot | Agent |
|---------|--------|
| Only generates text | Can **call tools** (functions you wrote): calculator, API, DB, file read |
| One-shot or chat | Often **loop**: think → act → observe → answer |

**Agent** here means: **LLM + tools + loop** (not sci-fi robots).

---

## What is a tool?

A **Python function** you expose to the model with a **name + JSON Schema for arguments**.  
The model **asks** to run it; **your code** runs it and **returns** the result to the model.

---

## 🤔 Q&A

### Q1: “Is this the same as RAG?”

**RAG** = retrieve documents → answer.  
**Tools** = run **code** (compute, HTTP, etc.). You can **combine** both (retrieve, then call a tool).

### Q2: “Who runs the tool?”

**Always your backend.** The model only **requests** `add(2,3)`; **you** execute and return `5`.

### Q3: “Why not parse JSON from the model by hand?”

You *can*, but **tool calling** is a standard format — fewer bugs, better models.

---

## Summary

Agent ≈ **LLM that can request function calls** + **your code that executes them**.  
Next: **JSON Schema** for tools.
