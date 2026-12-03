"""
Week 9+ — 03: Minimal FastAPI proxy to Groq (run with uvicorn)

From this folder:
  cd week9-plus && uvicorn llm_proxy:app --reload --port 8000

Then:
  GET  http://127.0.0.1:8000/health
  POST http://127.0.0.1:8000/chat  body: {"message": "Say hi in 3 words"}
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="LLM Proxy Demo")

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_API_BASE", "https://api.groq.com/openai/v1"),
)
MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")


class ChatIn(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}


@app.post("/chat")
def chat(body: ChatIn):
    if not os.getenv("GROQ_API_KEY"):
        raise HTTPException(500, "Server missing GROQ_API_KEY")
    try:
        r = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": body.message}],
            max_tokens=100,
        )
        text = r.choices[0].message.content
        return {"reply": text}
    except Exception as e:
        raise HTTPException(502, str(e)) from e
