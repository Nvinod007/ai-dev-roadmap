# Theory 7: Ingest and Query

**Pairs with:** `06_ingest_documents.py`

---

## Ingest (indexing)

1. Read files (`.txt`, `.md`, …).  
2. **Chunk** each file.  
3. **Embed** each chunk.  
4. **Add** to Chroma with **metadata** (e.g. `source`, `chunk_id`).

---

## Query

1. User asks a question.  
2. **Embed** the question (same model as ingest).  
3. **query** collection with `n_results=k`.  
4. **Get** chunks + metadata (for citations).

---

## Metadata (why it matters)

- **Citations** — “According to `policy.txt` …”  
- **Filters** — “Only search `user_id=5`” (later).  
- **Debugging** — see which file failed.

---

## 🤔 Q&A

### Q1: “Re-ingest when file changes?”

Yes — delete old chunks for that file or **replace** collection. Production systems use **sync jobs**.

### Q2: “What if retrieval returns nothing?”

Tell the user **“I don’t have information about that in the documents”** — don’t invent facts (reduces hallucination).

---

## Summary

Ingest = chunk + embed + store. Query = embed question + nearest chunks.  
Next: **full RAG prompt** + **LLM**.
