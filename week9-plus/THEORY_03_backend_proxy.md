# Theory 3: Why a Backend Proxy for LLMs?

**Pairs with:** `llm_proxy.py` (FastAPI)

---

## Browser → your API → Groq

| Direct from browser to Groq | Through your backend |
|-----------------------------|----------------------|
| `GROQ_API_KEY` visible in DevTools | Key stays on server |
| No per-user limits | You can rate-limit by user |
| Hard to add billing | You log usage per account |

---

## Minimal flow

1. Frontend `POST /chat` with `{ "message": "..." }`.  
2. Backend reads `GROQ_API_KEY`, calls Groq.  
3. Backend returns `{ "reply": "..." }`.

---

## 🤔 Q&A

### Q1: “Is FastAPI required?”

No — **Flask**, **Node**, **serverless** all work. FastAPI is common for Python APIs.

---

## Summary

Proxy = **control + secrets + rate limits**.  
Next: **rate limits** (THEORY_04).
