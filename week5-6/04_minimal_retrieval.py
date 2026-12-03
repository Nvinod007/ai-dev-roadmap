"""
Week 5-6 — 04: Minimal retrieval (Python lists + embeddings, no Chroma)
Run: python week5-6/04_minimal_retrieval.py

Read THEORY_05_minimal_retrieval.md first.
"""

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DOCS = [
    "Python is a programming language popular for AI and web development.",
    "Pizza is an Italian dish with dough, tomato sauce, and cheese.",
    "Machine learning models learn patterns from data.",
    "The capital of France is Paris.",
]


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def main():
    model = SentenceTransformer(MODEL_NAME)
    doc_emb = model.encode(DOCS, convert_to_numpy=True)

    question = "What language is used for artificial intelligence?"
    q_emb = model.encode([question], convert_to_numpy=True)[0]

    scores = [cosine(q_emb, doc_emb[i]) for i in range(len(DOCS))]
    ranked = sorted(range(len(DOCS)), key=lambda i: scores[i], reverse=True)

    print("Question:", question)
    print("\nTop documents (by cosine similarity):")
    for rank, i in enumerate(ranked[:3], 1):
        print(f"  {rank}. score={scores[i]:.4f}  {DOCS[i][:70]}...")


if __name__ == "__main__":
    main()
