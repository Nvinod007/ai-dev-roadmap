# Theory 8: When Agents Fail or Aren’t Needed

**Pairs with:** `07_mini_agent_cli.py`, `08_agent_review.py`

---

## Don’t use an agent when

- **Fixed pipeline** — same steps every time → plain code.  
- **RAG only** — retrieve + answer; no tools needed.  
- **Cost/latency** — each loop costs tokens and time.

---

## Failure modes

- **Over-calling tools** — cap iterations, clarify system prompt.  
- **Wrong tool** — better schemas and descriptions.  
- **Security** — never give shell access without sandboxing.

---

## Summary

Agents are **powerful, not universal**. Use when **dynamic tool choice** really helps.  
Optional: [THEORY_09_agents_extra.md](THEORY_09_agents_extra.md).
