# Theory 5: Minimal Retrieval (No DB Yet)

**Pairs with:** `04_minimal_retrieval.py`

---

## Idea

Before Chroma, you can implement RAG in **Python only**:

- A **list** of texts.  
- A **matrix** or list of **numpy** vectors.  
- Embed the query → **cosine similarity** to every row → **argsort** → top **k**.

This is **real** RAG logic — the database just makes it **fast at scale**.

---

## 🤔 Q&A

### Q1: “Why learn this if we use Chroma later?”

So you know **what the DB does** (nearest neighbor search). No magic.

### Q2: “When does a list break?”

Thousands of chunks might still be OK in RAM. **Millions** need a vector DB (indexing, disk, memory).

### Q3: “Is this production-ready?”

For learning — yes. For production — use a **vector DB** + monitoring.

---

## Summary

Retrieve = **embed query** + **compare to all chunk vectors** + **take top k**.  
Next: **vector databases** and **Chroma**.
