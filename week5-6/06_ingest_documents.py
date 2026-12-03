"""
Week 5-6 — 06: Ingest .txt files into Chroma
Run: python week5-6/06_ingest_documents.py

Read THEORY_07_ingest_and_query.md first.
"""

import uuid
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

BASE = Path(__file__).resolve().parent
CHROMA_PATH = BASE / "data" / "chroma_db"
SAMPLE_DIR = BASE / "data" / "sample_docs"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def chunk_text(text: str, chunk_size: int = 100, overlap: int = 25) -> list[str]:
    text = text.strip()
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks


def main():
    model = SentenceTransformer(MODEL_NAME)
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))

    try:
        client.delete_collection("sample_knowledge")
    except Exception:
        pass

    col = client.create_collection(name="sample_knowledge")

    all_ids, all_docs, all_embs, all_meta = [], [], [], []

    for path in sorted(SAMPLE_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for j, chunk in enumerate(chunk_text(text)):
            cid = str(uuid.uuid4())
            all_ids.append(cid)
            all_docs.append(chunk)
            all_meta.append({"source": path.name, "chunk_index": j})

    all_embs = model.encode(all_docs, convert_to_numpy=True).tolist()

    col.add(ids=all_ids, embeddings=all_embs, documents=all_docs, metadatas=all_meta)

    print(f"Ingested {len(all_ids)} chunks from {SAMPLE_DIR}")
    q = "What do cats do?"
    qe = model.encode([q], convert_to_numpy=True).tolist()
    out = col.query(query_embeddings=qe, n_results=2)
    print("\nTest query:", q)
    for doc, meta in zip(out["documents"][0], out["metadatas"][0]):
        print(f"  [{meta['source']}] {doc[:80]}...")


if __name__ == "__main__":
    main()
