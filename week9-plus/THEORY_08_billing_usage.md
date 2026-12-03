# Theory 8: Billing & Usage (Mental Model)

**Pairs with:** `08_smoke_test.py`

---

## What SaaS charges for

- **Subscriptions** (Stripe)  
- **Metered usage** (tokens, API calls) — you track **per user**  

---

## Minimal approach

1. **Count** tokens or requests per `user_id` in a DB.  
2. **Enforce** limits per plan.  
3. **Stripe** billing for money — not covered in one script; read their docs when you sell.

---

## 🤔 Q&A

### Q1: “Free tier?”

Common — cap **requests/day** per user to control cost.

---

## Summary

Usage tracking = **your DB** + **business rules**.  
Optional: [THEORY_09_launch_checklist.md](THEORY_09_launch_checklist.md).
