# Theory 2: Secrets & Environment

**Pairs with:** `02_secrets_pattern.py`

---

## Rules

1. **Never** commit `.env` or keys to Git.  
2. **CI/CD** injects secrets from the host (GitHub Secrets, Doppler, etc.).  
3. **Rotate** keys if leaked.

---

## Layers

- `APP_ENV=development` vs `production`  
- Different `.env` files **locally**; production uses **platform env vars**, not files on disk.

---

## 🤔 Q&A

### Q1: “Is `.env` in production?”

Usually **no** — platforms set env vars in the dashboard. **Docker** can pass `--env-file` carefully.

---

## Summary

Secrets = **env vars**, not source code.  
Next: **backend proxy** (THEORY_03).
