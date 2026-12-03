# Week 5–6: RAG (Retrieval-Augmented Generation)

**Read theory first, then run the matching Python file.** Written for complete beginners.

---

## Map: theory → practice

| # | Theory | Practice | You learn |
|---|--------|----------|-----------|
| 1 | [THEORY_01_what_is_rag.md](THEORY_01_what_is_rag.md) | `01_embeddings_local.py` | What RAG is; turn text into vectors |
| 2 | [THEORY_02_embeddings.md](THEORY_02_embeddings.md) | `01_embeddings_local.py` | Dimensions; cosine demo at end of script |
| 3 | [THEORY_03_chunking.md](THEORY_03_chunking.md) | `02_chunk_text.py` | Split long text; overlap |
| 4 | [THEORY_04_similarity.md](THEORY_04_similarity.md) | `03_cosine_similarity.py` | Cosine similarity |
| 5 | [THEORY_05_minimal_retrieval.md](THEORY_05_minimal_retrieval.md) | `04_minimal_retrieval.py` | Search with lists (no DB yet) |
| 6 | [THEORY_06_vector_databases_chroma.md](THEORY_06_vector_databases_chroma.md) | `05_chroma_setup.py` | Why vector DBs; Chroma hello-world |
| 7 | [THEORY_07_ingest_and_query.md](THEORY_07_ingest_and_query.md) | `06_ingest_documents.py` | Ingest files; top-k; metadata |
| 8 | [THEORY_08_rag_pipeline_and_pitfalls.md](THEORY_08_rag_pipeline_and_pitfalls.md) | `07_rag_answer.py`, `08_rag_mini_project.py` | Full RAG + Groq; pitfalls; mini project |
| 9 | [THEORY_09_rag_extra_details.md](THEORY_09_rag_extra_details.md) | *(read-only)* | PDFs, hybrid search, security, re-embed, costs, frameworks |

---

## Suggested pace

| Week | Do these |
|------|----------|
| **Week 5** | Theory 01–05 + scripts `01`–`04` |
| **Week 6** | Theory 06–08 + scripts `05`–`08` |

---

## Commands

```bash
pip install -r requirements.txt
python week5-6/01_embeddings_local.py
# … through 08
```

First run downloads the embedding model once (~90MB).

---

## Data

`data/sample_docs/*.txt` — used by `06` and `08`.

## Topic coverage

Core topics: THEORY_01–08 + scripts `01`–`08`. **Extra** edge cases (PDFs, hybrid search, security, cost, frameworks): [THEORY_09_rag_extra_details.md](THEORY_09_rag_extra_details.md).
