# Theory 5: Multiple Tools

**Pairs with:** `04_multi_tools.py`

---

## Idea

Register **several** tools (e.g. `get_weather`, `calculate`).  
The model **chooses** based on user text — **routing** without hardcoded `if/else` in your app (though you can add safety checks).

---

## Design tips

- **Clear descriptions** — “Returns current weather for a city name string.”  
- **Distinct names** — `search_products` vs `search_docs` not both `search`.  
- **Small parameters** — prefer one structured object vs ten loose args.

---

## 🤔 Q&A

### Q1: “Wrong tool picked?”

Improve descriptions, add examples in system prompt, or reduce number of tools.

---

## Summary

More tools = more power + more **routing** responsibility.  
Next: **errors & guardrails** (THEORY_06).
