"""
Week 5-6 — 07: Full RAG — retrieve + Groq
Run: python week5-6/07_rag_answer.py

Requires GROQ_API_KEY in .env. Run 06_ingest_documents.py first.
Read THEORY_08_rag_pipeline_and_pitfalls.md first.
"""

import os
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


def build_prompt(context_chunks: list[str], question: str) -> str:
    joined = "\n---\n".join(context_chunks)
    return f"""Answer using ONLY the context below. If the answer is not there, say "I don't know from the provided documents."

Context:
{joined}

Question: {question}
"""


def main():
    question = "How is espresso made?"
    embedder = SentenceTransformer(MODEL_NAME)
    chroma = chromadb.PersistentClient(path=str(CHROMA_PATH))
    try:
        col = chroma.get_collection("sample_knowledge")
    except Exception:
        print("Run first: python week5-6/06_ingest_documents.py")
        raise

    q_emb = embedder.encode([question], convert_to_numpy=True).tolist()
    out = col.query(query_embeddings=q_emb, n_results=3)
    chunks = out["documents"][0]

    prompt = build_prompt(chunks, question)
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
        temperature=0.2,
    )
    answer = response.choices[0].message.content
    print("Question:", question)
    print("\nAnswer:\n", answer)
    print("\nSources:", out["metadatas"][0])


if __name__ == "__main__":
    main()
