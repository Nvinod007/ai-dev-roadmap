# Week 9+ — 07: Minimal Docker image for a Python API (template)
# Build from repo root: docker build -f week9-plus/Dockerfile -t ai-proxy .
# Adjust paths if your entrypoint differs.

FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY week9-plus/llm_proxy.py ./llm_proxy.py

ENV APP_ENV=production
# Set GROQ_API_KEY at runtime: docker run -e GROQ_API_KEY=...

EXPOSE 8000
CMD ["uvicorn", "llm_proxy:app", "--host", "0.0.0.0", "--port", "8000"]
