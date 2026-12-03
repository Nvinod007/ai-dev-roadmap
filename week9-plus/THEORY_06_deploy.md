# Theory 6: Deployment & Health Checks

**Pairs with:** `06_health_check.py`

---

## Health endpoint

`GET /health` → `200 OK` so load balancers and orchestrators know the process is alive.

---

## Deploy options

| Option | Notes |
|--------|--------|
| **VM + systemd** | Simple |
| **Docker** | Reproducible (THEORY_07) |
| **PaaS** (Railway, Render, Fly) | Less ops |
| **Serverless** | Cold starts; good for APIs |

---

## 🤔 Q&A

### Q1: “HTTPS?”

Always in production — terminate TLS at **reverse proxy** or load balancer.

---

## Summary

Health = **ops**; HTTPS = **table stakes**.  
Next: **containers** (THEORY_07).
