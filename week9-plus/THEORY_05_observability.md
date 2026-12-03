# Theory 5: Observability (Logs)

**Pairs with:** `05_logging_json.py`

---

## What to log

- Request id, latency, status code  
- **Never** log full prompts or PII in production without policy  

---

## Structured logs

JSON lines → easy to search in Datadog, CloudWatch, etc.

---

## 🤔 Q&A

### Q1: “Traces?”

**OpenTelemetry** later — start with **good logs**.

---

## Summary

Log **enough to debug**, not secrets.  
Next: **deploy** (THEORY_06).
