"""
Week 5-6 — 02: Chunking text
Run: python week5-6/02_chunk_text.py

Read THEORY_03_chunking.md first.
"""

from pathlib import Path

BASE = Path(__file__).resolve().parent


def chunk_text(text: str, chunk_size: int = 120, overlap: int = 30) -> list[str]:
    """
    Simple character-based chunks (good for learning).
    Production often uses token-based splitters.
    """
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
    sample = (BASE / "data" / "sample_docs" / "01_pets.txt").read_text(encoding="utf-8")
    print("Original length:", len(sample), "characters\n")

    chunks = chunk_text(sample, chunk_size=80, overlap=20)
    for i, c in enumerate(chunks):
        print(f"--- Chunk {i} ({len(c)} chars) ---")
        print(repr(c[:200]))
        print()


if __name__ == "__main__":
    main()
