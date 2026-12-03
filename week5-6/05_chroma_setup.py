"""
Week 5-6 — 05: Chroma vector database (persistent)
Run: python week5-6/05_chroma_setup.py

Read THEORY_06_vector_databases_chroma.md first.
Creates ./data/chroma_db under week5-6 (gitignored).
"""

from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

BASE = Path(__file__).resolve().parent
CHROMA_PATH = BASE / "data" / "chroma_db"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def main():
    model = SentenceTransformer(MODEL_NAME)
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))

    # Fresh demo collection (delete if re-run same name — Chroma may error on duplicate ids)
    try:
        client.delete_collection("lesson_demo")
    except Exception:
        pass

    col = client.create_collection(
        name="lesson_demo",
        metadata={"description": "Week 5-6 learning"},
    )

    docs = [
        "RAG combines retrieval with a language model.",
        "Vector databases store embeddings for similarity search.",
    ]
    emb = model.encode(docs, convert_to_numpy=True).tolist()

    col.add(
        ids=["doc0", "doc1"],
        embeddings=emb,
        documents=docs,
        metadatas=[{"topic": "rag"}, {"topic": "storage"}],
    )

    q = "How do we find similar documents?"
    q_emb = model.encode([q], convert_to_numpy=True).tolist()

    out = col.query(query_embeddings=q_emb, n_results=2)
    print("Query:", q)
    print("IDs:", out["ids"][0])
    print("Documents:", out["documents"][0])
    print("Distances (lower often means closer in Chroma default):", out["distances"][0])


if __name__ == "__main__":
    main()
