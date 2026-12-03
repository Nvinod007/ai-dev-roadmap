"""
Week 5-6 — 03: Cosine similarity with NumPy
Run: python week5-6/03_cosine_similarity.py

Read THEORY_04_similarity.md first.
"""

import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def main():
    # Tiny fake vectors (2D) so you can visualize "closer" vs "farther"
    query = np.array([1.0, 0.0])
    doc_a = np.array([0.95, 0.1])  # somewhat aligned with query
    doc_b = np.array([0.0, 1.0])  # perpendicular

    print("Cosine similarity with query [1, 0]:")
    print(f"  doc_a: {cosine_similarity(query, doc_a):.4f}")
    print(f"  doc_b: {cosine_similarity(query, doc_b):.4f}")
    print("Higher = more similar direction (for real text, use embedding vectors).")


if __name__ == "__main__":
    main()
