"""
Week 5-6 — 01: Embeddings locally (no embedding API key)
Run: python week5-6/01_embeddings_local.py

Read THEORY_01_what_is_rag.md and THEORY_02_embeddings.md first.
First run downloads the model (~90MB).

Optional: set HF_TOKEN in .env (see .env.example) so Hugging Face Hub uses
authenticated downloads (higher rate limits, fewer warnings).
"""

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def main():
    print("Loading model (first time may download ~90MB)...\n")
    model = SentenceTransformer(MODEL_NAME)

    sentences = [
        "The weather is nice today.",
        "It is sunny and warm outside.",
        "The stock market fell yesterday.",
    ]

    # One embedding per sentence; shape (3, 384) for this model
    embeddings = model.encode(sentences, convert_to_numpy=True)

    print("Model:", MODEL_NAME)
    print("Shape (num_sentences, dimensions):", embeddings.shape)
    print("So each sentence becomes a vector of length", embeddings.shape[1])
    print()

    # Similar sentences (0 and 1) should be closer than (0 and 2)
    from numpy import dot
    from numpy.linalg import norm

    def cosine(a, b):
        return float(dot(a, b) / (norm(a) * norm(b)))

    print("Cosine similarity (see THEORY_04):")
    print(f"  Sentence 0 vs 1 (similar topic): {cosine(embeddings[0], embeddings[1]):.4f}")
    print(f"  Sentence 0 vs 2 (different topic): {cosine(embeddings[0], embeddings[2]):.4f}")
    print()
    print("Higher = more similar meaning.")


if __name__ == "__main__":
    main()
