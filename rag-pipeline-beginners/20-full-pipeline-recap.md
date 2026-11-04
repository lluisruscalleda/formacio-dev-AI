# Step 20. Full Pipeline Recap

## End-to-end picture

RAG splits into an **indexing phase** (run when documents change) and a **query phase** (run for every user question). Components are replaceable: loaders, splitters, embedding models, vector stores, retrievers, prompt builders, and LLMs can be swapped without redesigning the whole system.

## Indexing phase (index once)

1. **Sources** — PDFs, web, databases, tickets, code, APIs; attach metadata and permissions early.
2. **Load & preprocess** — Extract text, clean noise, normalize structure, enrich metadata.
3. **Chunk** — Choose size, overlap, and strategy (structure-aware often works best).
4. **Embed** — Same model (or compatible) for all chunks; store vectors with text and metadata in a vector database (FAISS, Chroma, Pinecone, etc.).
5. **Persist** — Save index and chunk store; re-index when sources change.

```
Documents → Load/Clean → Chunk → Embed → Vector DB (+ metadata)
```

## Query phase (every question)

1. **Embed query** — Use the same embedding model as indexing.
2. **Retrieve** — Similarity search (top-K, threshold, metadata filters); optional hybrid search, reranking, deduplication.
3. **Build context** — Order by relevance, label sources, trim to context window.
4. **Prompt LLM** — System rules + retrieved context + question; require citations and "I do not know" when evidence is missing.
5. **Return** — Answer with sources, or "not found" when retrieval is weak.

```
Question → Query embedding → Retrieve top-K → Context → Prompt + LLM → Answer + citations
```

## Evaluate and improve

- Measure **retrieval** (Recall@K, Precision@K, MRR) and **generation** (faithfulness, correctness, citations) separately.
- Build a small test set of questions with expected sources and answers.
- **Improve retrieval first:** data quality → chunking → hybrid retrieval → reranking → prompt → model size.
- Production: latency, cost, caching, access control, PII, prompt-injection defenses, monitoring.

## Minimal project path (from this series)

1. Small `rag-project` with a few trusted PDFs, `ingest.py`, FAISS + `chunks.json`, and `ask.py`.
2. Index with sentence-transformers + FAISS; query with top-K retrieval and a grounded prompt template.
3. Add scale, hybrid search, and ops only after baseline retrieval quality is acceptable.

## Key takeaway

Index once with clean data and consistent embeddings; for every query retrieve authorized evidence first, then generate; evaluate and tune retrieval before chasing a bigger LLM.

---

[← Prev](19-evaluation-and-production-basics.md) | [Index](index.md)
