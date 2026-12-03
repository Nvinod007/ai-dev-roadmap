# Theory 4: Rate Limits

**Pairs with:** `04_rate_limit_stub.py`

---

## Why

- **Cost** — LLM tokens cost money.  
- **Abuse** — one user could spam your API.  
- **Provider limits** — Groq/OpenAI have per-minute caps.

---

## Patterns

- **Per IP** (simple)  
- **Per user id** (after auth)  
- **Token bucket** / sliding window

---

## 🤔 Q&A

### Q1: “In-memory limiter?”

Fine for **one server**. Use **Redis** when you scale horizontally.

---

## Summary

Rate limit before you call the LLM.  
Next: **logging** (THEORY_05).
