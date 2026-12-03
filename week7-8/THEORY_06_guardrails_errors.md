# Theory 6: Guardrails & Tool Errors

**Pairs with:** `05_tool_errors.py`

---

## What can go wrong

| Issue | What to do |
|-------|------------|
| Invalid JSON in `arguments` | try/except; return error string to model or retry |
| Tool timeout (HTTP) | Timeout + friendly error in tool result |
| Permission (file delete) | Don’t expose dangerous tools; validate paths |
| Model loops forever | **Max iterations** + stop |

---

## User-facing messages

Don’t leak stack traces. Log server-side; user sees “Something went wrong, try again.”

---

## 🤔 Q&A

### Q1: “Let the model fix bad args?”

Sometimes: return `"Error: city must be a string"` as tool content and let the model retry — **bounded** iterations only.

---

## Summary

Treat tools like **untrusted input** + **external I/O**: validate, timeout, cap loops.  
Next: **copilot patterns** (THEORY_07).
