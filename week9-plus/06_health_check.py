"""
Week 9+ — 06: What a /health endpoint returns (see llm_proxy.py)
Run: python week9-plus/06_health_check.py
"""

# The real endpoint is GET /health in llm_proxy.py — load balancers ping it.
EXAMPLE = {"status": "ok", "model": "llama-3.1-8b-instant"}

print("Example JSON body for GET /health:\n", EXAMPLE)
print("\nSecurity headers (CORS, X-Frame-Options, etc.) go on a reverse proxy — see THEORY_09_launch_checklist.md")
