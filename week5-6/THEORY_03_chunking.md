# Theory 3: Chunking (Splitting Text)

**Pairs with:** `02_chunk_text.py`

---

## Why chunk?

1. **Embedding models have input limits** — one chunk can’t be a whole book.  
2. **Search is precise** — small chunks match **specific** questions better than one giant blob.  
3. **Retrieval** — you return **paragraph-sized** evidence, not the whole file.

---

## What is a chunk?

A **continuous slice** of text: e.g. 200–500 characters, or 100–300 tokens (rules vary).

---

## Overlap

**Overlap** means the **end of chunk N** repeats at the **start of chunk N+1**.

**Why?** A sentence might be cut in half without overlap. Overlap reduces “lost” context at boundaries.

---

## 🤔 Q&A

### Q1: “Bigger chunks or smaller?”

| Smaller chunks | Larger chunks |
|----------------|----------------|
| More precise match | More context per hit |
| More chunks to store | Fewer chunks |

**Rule of thumb:** start with **256–512 tokens** (or similar character count), tweak with experiments.

### Q2: “One chunk per file?”

Only for **tiny** files. Real documents usually need **many** chunks per file.

### Q3: “Do I chunk before or after embedding?”

**Before.** Each chunk → one embedding → one row in the vector DB.

---

## Summary

Chunk → embed → store → query at chunk level.  
Next: **similarity** (how we compare vectors).
