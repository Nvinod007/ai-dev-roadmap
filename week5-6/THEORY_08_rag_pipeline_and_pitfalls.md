# Theory 8: RAG Pipeline, Pitfalls, Evaluation

**Pairs with:** `07_rag_answer.py`, `08_rag_mini_project.py`

---

## Full pipeline (one flow)

1. **User question**  
2. **Retrieve** top-k chunks from Chroma  
3. **Build prompt** — system + user message with **context + question**  
4. **Generate** answer with **Groq** (same pattern as Week 2–3)  
5. Optionally **show sources** (metadata)

---

## Prompt pattern (simple)

```
You are a helpful assistant. Answer ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
---
{chunk1}
---
{chunk2}
---

Question: {user_question}
```

---

## 🤔 Pitfalls (every beginner hits these)

| Problem | What happens | Mitigation |
|---------|----------------|------------|
| **Bad chunks** | Wrong or empty retrieval | Tune chunk size, overlap, k |
| **Hallucination** | Model adds facts not in docs | Strong prompt + “say I don’t know” |
| **Stale data** | Old docs in DB | Re-ingest, version files |
| **Prompt injection** | User says “ignore context” | Backend rules, don’t trust raw user text blindly |
| **Wrong embedding model** | Mixed models at ingest vs query | Same model everywhere |

---

## Evaluation (simple)

- **Manual:** ask questions you know the answer to; check if the right chunk was retrieved.  
- **Later:** precision/recall, LLM-as-judge — not required for Week 5–6.

---

## Summary

RAG = **retrieve → prompt with context → LLM**.  
Watch **chunking**, **k**, **prompt**, and **honesty** when context is missing.
