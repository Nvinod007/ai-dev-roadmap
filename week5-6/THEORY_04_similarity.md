# Theory 4: Similarity (Cosine)

**Pairs with:** `03_cosine_similarity.py`

---

## What we need

Given: **query embedding** + **many chunk embeddings**.  
Goal: find **which chunks are most similar** to the query.

---

## Cosine similarity

Measures the **angle** between two vectors (not the length).

- **1.0** → same direction (very similar meaning).  
- **0.0** → perpendicular (unrelated).  
- **-1.0** → opposite (rare for text embeddings).

We usually **sort chunks by score** and take **top k** (e.g. 3 or 5).

---

## 🤔 Q&A

### Q1: “Why not Euclidean distance?”

You can use it. Cosine is standard for **text embeddings** because it cares about **direction** (meaning), not vector length.

### Q2: “Do I need to know the math?”

For building apps: **use a library** — `numpy` or the DB. Understanding “higher = more similar” is enough at first.

### Q3: “What is k?”

**k** = how many chunks you retrieve. **k=3** means “three best chunks.” Too small → miss context. Too large → noise and cost.

---

## Summary

Similarity score → rank chunks → pick top **k** for the prompt.  
Next: **minimal retrieval** without a database.
