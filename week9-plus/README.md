# Week 9+: Production & SaaS

**Secrets, API shape, deployment, billing mindset** — theory + small runnable examples.

---

## Map: theory → practice

| # | Theory | Practice | You learn |
|---|--------|----------|-----------|
| 1 | [THEORY_01_prod_mindset.md](THEORY_01_prod_mindset.md) | `01_config_env.py` | Dev vs prod |
| 2 | [THEORY_02_secrets.md](THEORY_02_secrets.md) | `02_secrets_pattern.py` | Env secrets |
| 3 | [THEORY_03_backend_proxy.md](THEORY_03_backend_proxy.md) | `llm_proxy.py` | FastAPI + `/chat` + `/health` |
| 4 | [THEORY_04_rate_limits.md](THEORY_04_rate_limits.md) | `04_rate_limit_stub.py` | In-memory limiter |
| 5 | [THEORY_05_observability.md](THEORY_05_observability.md) | `05_logging_json.py` | JSON logs |
| 6 | [THEORY_06_deploy.md](THEORY_06_deploy.md) | `06_health_check.py` | Health response shape |
| 7 | [THEORY_07_containers.md](THEORY_07_containers.md) | `Dockerfile` | Container template |
| 8 | [THEORY_08_billing_usage.md](THEORY_08_billing_usage.md) | `08_smoke_test.py` | Ping `/health` |

**Read-only:** [THEORY_09_launch_checklist.md](THEORY_09_launch_checklist.md)

---

## Run scripts

```bash
python week9-plus/01_config_env.py
# …
```

## Run API (FastAPI)

```bash
cd week9-plus
uvicorn llm_proxy:app --reload --port 8000
```

Then in another terminal:

```bash
python week9-plus/08_smoke_test.py
```

---

## Note

Week 9+ is **concept-heavy**. Real SaaS adds **auth (OAuth)**, **Stripe**, **Postgres** — build on top of these patterns in your own apps.
