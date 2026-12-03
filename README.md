# AI Dev Roadmap

**Python, LLM APIs, RAG, Agents & Copilots — building AI-powered products from scratch.**

A hands-on learning journey to become an AI / Generative AI application developer. Each week combines **theory** (why) with **practice** (code).

## How to Learn (Theory + Practice)

For every topic:

1. **Read the theory doc** — Understand concepts before coding
2. **Run the Python file** — See it in action
3. **Modify and experiment** — Break things, fix them, learn

Theory files live in each week folder: `week1/THEORY.md`, `week2/THEORY_*.md`, `week3-4/THEORY_*.md`, `week5-6/THEORY_*.md`, `week7-8/THEORY_*.md`, `week9-plus/THEORY_*.md`

---

## Learning Roadmap

| Phase        | Duration        | Focus                                                             | Status       |
| ------------ | --------------- | ----------------------------------------------------------------- | ------------ |
| **Week 1**   | Python Essentials | Variables, functions, HTTP, env vars                              | ✅ Completed |
| **Week 2**   | LLM APIs + Prompt Engineering | System/user messages, prompt patterns, API params, error handling | ✅ Completed |
| **Week 3–4** | Chat & Context  | AI chat apps, streaming, context windows                          | ✅ Completed |
| **Week 5–6** | RAG             | Embeddings, chunking, vector DBs, retrieval-augmented generation | ✅ Ready     |
| **Week 7–8** | Agents & Copilots | Tools, function calling, agent patterns                           | ✅ Ready     |
| **Week 9+**  | Production & SaaS | Secrets, proxy, deploy, billing mindset                         | ✅ Ready     |

**Week 5–6** — [week5-6/README.md](week5-6/README.md)  
**Week 7–8** — [week7-8/README.md](week7-8/README.md)  
**Week 9+** — [week9-plus/README.md](week9-plus/README.md)

---

## Tech Stack

- **Language:** Python
- **LLM API:** Groq (free tier)
- **Embeddings (Week 5–6):** sentence-transformers (local), Chroma
- **API (Week 9+):** FastAPI, Uvicorn
- **Tools:** `requests`, `python-dotenv`, `openai`, `numpy`, `chromadb`, `sentence-transformers`

---

## Project Structure

```
├── week1/ … week3-4/
├── week5-6/        # RAG — THEORY_01–09 + 01–08.py + data/
├── week7-8/        # Agents — THEORY_01–09 + 01–08.py + data/
├── week9-plus/     # Production — THEORY_01–09 + scripts + Dockerfile + llm_proxy.py
├── .env.example
└── requirements.txt
```

---

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file with your `GROQ_API_KEY`. Get one at https://console.groq.com/keys

Week **7–8** tool calling: set `GROQ_MODEL=llama-3.3-70b-versatile` if a smaller model omits `tool_calls`.
