# Theory 2: Embeddings (Plain English)

**Pairs with:** `01_embeddings_local.py`

---

## What is an embedding?

A **list of numbers** (a vector) that represents the **meaning** of a piece of text.

- Similar meanings → vectors are **close** in space.  
- Different meanings → vectors are **far apart**.

---

## Why numbers?

Models can’t “read” like humans. They turn text into math. Distance between vectors ≈ similarity of meaning.

---

## 🤔 Q&A

### Q1: “How many numbers?”

Depends on the model. Example: **384 numbers** for `all-MiniLM-L6-v2`. That’s the **dimension** (size) of the vector.

### Q2: “Is it the same as the LLM?”

**No.**  

- **Embedding model** → small, fast; outputs a vector.  
- **LLM (Groq, etc.)** → large; outputs **text**.

We use embeddings for **search**, LLM for **answers**.

### Q3: “Do I need an API for embeddings?”

In this course we use **sentence-transformers** on your machine: **no extra API key** for embeddings.  
(Some teams use OpenAI embeddings instead — same idea.)

### Q4: “Same word = same vector every time?”

For a fixed model, **yes** — same input text → same vector (deterministic).

---

## Summary

| Term | Meaning |
|------|---------|
| Embedding | Vector of numbers = text meaning |
| Dimension | Length of that vector (e.g. 384) |
| Model | `all-MiniLM-L6-v2` in our scripts |

Next: **chunking** — long documents don’t fit in one vector; we split them.
