"""
Week 5-6 — 08: Mini project — ask your own question
Run: python week5-6/08_rag_mini_project.py "Your question here"

Requires: pip install … and 06_ingest_documents.py run once.
"""

import os
import sys
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer

BASE = Path(__file__).resolve().parent
CHROMA_PATH = BASE / "data" / "chroma_db"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_API_BASE", "https://api.groq.com/openai/v1"),
)
LLM_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")


def rag_answer(question: str, k: int = 3) -> None:
    embedder = SentenceTransformer(MODEL_NAME)
    chroma = chromadb.PersistentClient(path=str(CHROMA_PATH))
    try:
        col = chroma.get_collection("sample_knowledge")
    except Exception:
        print("Run first: python week5-6/06_ingest_documents.py")
        raise

    q_emb = embedder.encode([question], convert_to_numpy=True).tolist()
    out = col.query(query_embeddings=q_emb, n_results=k)
    chunks = out["documents"][0]
    context = "\n---\n".join(chunks)

    prompt = f"""Answer using ONLY the context. If missing, say you don't know.

Context:
{context}

Question: {question}
"""

    r = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=400,
        temperature=0.2,
    )
    print(r.choices[0].message.content)
    print("\n--- Retrieved from ---")
    for meta, doc in zip(out["metadatas"][0], out["documents"][0]):
        src = meta.get("source", "?")
        print(f"  [{src}] {doc[:60]}...")


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "What animals are mentioned in the docs?"
    print("Question:", q, "\n")
    rag_answer(q)
