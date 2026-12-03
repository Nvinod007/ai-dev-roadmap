# Theory 7: Containers (Docker)

**Pairs with:** `Dockerfile`

---

## Why Docker

- Same environment **dev → prod**  
- **One command** to run  
- Fits **Kubernetes** later if needed  

---

## Minimal flow

1. `FROM python:3.12-slim`  
2. `COPY` app + `requirements.txt`  
3. `pip install`  
4. `CMD` to run **uvicorn** or your server  

---

## 🤔 Q&A

### Q1: “`.env` in image?”

**No** — pass env at **runtime** (`docker run -e`).

---

## Summary

Docker = **packaging**; secrets still **at runtime**.  
Next: **billing** (THEORY_08).
