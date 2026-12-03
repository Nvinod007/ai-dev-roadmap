# Theory 7: Copilot-Style Patterns

**Pairs with:** `06_copilot_stub.py`

---

## What “copilot” usually means

- **Editor context** — open file, selection, cursor.  
- **Tools** — run tests, read file, format.  
- **Short answers** — inline suggestions vs long chat.

---

## Data you might pass

- `system` + **file path** + **snippet** + user instruction.  
- Same tool-calling stack; **context** is richer.

---

## 🤔 Q&A

### Q1: “Is this different from agents?”

Same **mechanism** (LLM + tools); **UX** and **context** differ (IDE vs web chat).

---

## Summary

Copilot = **tight context** + **tools** + **fast loop**.  
Next: **limits** (THEORY_08).
