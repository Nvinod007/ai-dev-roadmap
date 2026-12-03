# Theory 1: Production Mindset (Layman)

**Pairs with:** `01_config_env.py`

---

## Dev vs production

| Dev | Production |
|-----|------------|
| Keys on laptop | Keys on server only |
| One user (you) | Many users; abuse possible |
| Errors in terminal | Errors logged; users see friendly text |

**Production** = **reliable, safe, observable** — not “more code for fun.”

---

## 🤔 Q&A

### Q1: “Do I need Kubernetes on day one?”

No. **Small API + one VM or PaaS** is enough for learning. K8s comes when scale requires it.

### Q2: “What is the first production step?”

**Never expose LLM API keys to the browser.** Backend proxy first (THEORY_03).

---

## Summary

Think **secrets, limits, logs, deploy** — see next theory files.
