# Theory 9: Extra RAG Details (Nothing Missed)

**Optional deep end** — read after THEORY_01–08. Same layman style.

---

## 1. File types beyond `.txt`

| Type | What you do |
|------|-------------|
| **Markdown** | Same as text; chunking often easier (headers). |
| **PDF** | Use a library (`pypdf`, `pdfplumber`) to **extract text** first, then chunk. Tables/images need extra handling. |
| **HTML / web** | Strip tags or use readability; then chunk. |
| **Code** | Chunk by function/file; overlap carefully so you don’t split mid-function. |

**Rule:** RAG works on **plain text strings**. Anything else → convert to text first.

---

## 2. Hybrid search (keyword + vector)

- **Vector search** = “meaning” similarity.  
- **Keyword (BM25)** = exact words (names, SKUs, error codes).

**Hybrid** = merge both scores (or run two searches, merge results). Useful when users type **exact IDs** embeddings might miss.

---

## 3. Re-embedding when you change the model

If you switch embedding models, **old vectors are invalid** in the new space. You must **re-ingest** everything with the new model.

---

## 4. Security (small but critical)

| Risk | Mitigation |
|------|------------|
| **API keys in frontend** | Never; proxy on backend (Week 9+). |
| **Chroma exposed on network** | Don’t expose DB port publicly without auth. |
| **Prompt injection in RAG** | User question can try to override context; validate and log. |
| **PII in chunks** | Redact before ingest if regulated data. |

---

## 5. Cost & latency (mental model)

| Step | Cost |
|------|------|
| Embed query | Cheap / local if sentence-transformers |
| Vector search | Usually cheap |
| LLM answer | Priced by tokens (like Week 3–4) |

**Latency:** retrieval (ms) + LLM (seconds). Cache hot queries in production if needed.

---

## 6. Libraries (LangChain, LlamaIndex)

They **wrap** the same ideas: chunk → embed → store → retrieve → prompt.  
You can build **without** them first (this course), then adopt a framework when projects grow.

---

## 7. Evaluation (one step beyond)

- **Faithfulness:** does the answer stick to retrieved chunks?  
- **Hit rate:** did the right chunk appear in top-k?  
- Manual review is enough for learning; metrics come later.

---

## Checklist: “Did I cover everything?”

- [x] What RAG is  
- [x] Embeddings & dimensions  
- [x] Chunking & overlap  
- [x] Cosine similarity & top-k  
- [x] Minimal retrieval (lists)  
- [x] Vector DB & Chroma  
- [x] Ingest & metadata  
- [x] Full pipeline & pitfalls  
- [x] This file: file types, hybrid, security, re-embed, cost, frameworks, eval  

You’re not missing a “secret” topic — depth comes from **your data** and **tuning** chunk size, k, and prompts.
