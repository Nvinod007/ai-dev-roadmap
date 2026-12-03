# Theory 6: Vector Databases + Chroma

**Pairs with:** `05_chroma_setup.py`

---

## Why a vector database?

- **Persistence** — store on disk; restart app without re-embedding everything.  
- **Speed** — optimized **approximate** nearest neighbor (ANN) at large scale.  
- **Metadata** — filter by `file_id`, `date`, `user_id`, etc.  
- **Operations** — add, delete, update collections.

---

## Chroma (what we use)

- **Open source**, **local** first, simple API.  
- Good for **learning** and **small/medium** apps.  
- Alternatives: **FAISS**, **Qdrant**, **Weaviate**, **pgvector** (Postgres).

---

## Core words

| Term | Meaning |
|------|---------|
| **Collection** | Like a table — one set of vectors + metadata |
| **Document** | Often one chunk of text + metadata |
| **Embedding** | Vector stored in the collection |
| **Query** | Embed question → **query** collection → get nearest neighbors |

---

## 🤔 Q&A

### Q1: “Is Chroma a separate server?”

Can run **embedded** in Python (our scripts). **No Docker required** for basics.

### Q2: “Where is data on disk?”

We use a **persistent folder** (e.g. `./data/chroma_db`). Add it to `.gitignore`.

### Q3: “Same embedding model forever?”

You **must** use the **same** embedding model for **ingest** and **query** — otherwise vectors live in different “spaces” and search breaks.

---

## Summary

Chroma = **store + search** vectors with metadata.  
Next: **ingest** real files and **query**.
