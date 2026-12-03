# Theory 1: What Is RAG? (Layman)

**Pairs with:** `01_embeddings_local.py`

---

## The problem in one sentence

A chat model **does not know your private files** (PDFs, wikis, tickets). It only knows what was in its training — and that gets old fast.

---

## What RAG stands for

**R**etrieval — find the **right pieces** of text from **your** storage.  
**A**ugmented — **add** those pieces to the prompt.  
**G**eneration — the LLM **writes the answer** using that context.

So: **look up → paste into prompt → answer**.

---

## 🤔 Q&A

### Q1: “Why not just paste my whole 500-page PDF into ChatGPT?”

Three reasons:

1. **Context limit** — models accept only so many tokens.
2. **Cost & speed** — sending everything every time is expensive and slow.
3. **Noise** — most of the PDF is irrelevant to one question.

RAG sends **only the relevant chunks**.

### Q2: “Is RAG the same as fine-tuning?”

**No.**

| Fine-tuning | RAG |
|-------------|-----|
| Retrain model weights on your data | No retraining; keep docs in a store |
| Expensive, slow to update | Update docs anytime |
| Good for style / behavior | Good for **facts from documents** |

You can use both, but RAG is usually the first step for “answer from my docs.”

### Q3: “What do I need to build RAG?”

1. **Chunks** — split documents into pieces.  
2. **Embeddings** — turn each chunk into a vector (number list).  
3. **Store** — save vectors in a **vector database** (or a simple list).  
4. **Query** — embed the user’s question; find **nearest** chunks.  
5. **Prompt** — “Using only this context: … Answer: …”

---

## Summary

RAG = **retrieve relevant text** → **put it in the prompt** → **let the LLM answer**.  
Next theory: embeddings (what those vectors are).
