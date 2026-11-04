# Vector database handbook — 18 steps

Formacio study document · Carousel: **Vector Database Handbook**
This topic covers vector database fundamentals, similarity search, and a **Qdrant local** mini project (“Search My Notes”): load plain-text notes, chunk, embed with `sentence-transformers`, store in a local collection, run semantic search with metadata filters, then connect retrieval to RAG. Slide text is in English; steps link in order with no image assets.

## Ingest and search flow

```mermaid
flowchart LR
  subgraph Ingest["Ingestion (ingest.py)"]
    F[data/*.txt] --> L[Load files]
    L --> C[Chunk text]
    C --> E[Embed chunks]
    E --> Q[(Qdrant local path=vector_db)]
  end
  subgraph Search["Search (search.py)"]
    U[User question] --> QE[Query embedding]
    QE --> S[Similarity + optional filter]
    Q --> S
    S --> R[Ranked chunks + sources]
  end
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Vector Database Fundamentals](01-vector-database-fundamentals.md) | Embeddings, semantic retrieval, and how vector DBs differ from traditional stores. |
| 2 | [Keyword vs Semantic Search](02-keyword-vs-semantic-search.md) | Word matching vs meaning; hybrid search with BM25 and vectors. |
| 3 | [Vectors & Embeddings Explained](03-vectors-and-embeddings-explained.md) | Vectors as numbers; embeddings as meaning in high-dimensional space. |
| 4 | [How Text Becomes an Embedding](04-how-text-becomes-an-embedding.md) | Tokenization, encoding, dimensions, and same-model compatibility. |
| 5 | [Measuring Vector Similarity](05-measuring-vector-similarity.md) | Cosine, dot product, Euclidean distance, ranking, and top-k. |
| 6 | [What a Vector Database Stores](06-what-a-vector-database-stores.md) | ID, vector, text, payload metadata, and collections. |
| 7 | [How Vector Search Works Internally](07-how-vector-search-works-internally.md) | Query flow, exact vs ANN search, HNSW, and recall. |
| 8 | [Mini Project — Search My Notes](08-mini-project-search-my-notes.md) | Project layout, Qdrant local client, install, and workflow. |
| 9 | [Prepare & Load Dataset](09-prepare-and-load-dataset.md) | UTF-8 `.txt` files, `load_files()`, and document objects. |
| 10 | [Chunking Documents](10-chunking-documents.md) | Size, overlap, word chunker, and quality trade-offs. |
| 11 | [Generate Embeddings for Chunks](11-generate-embeddings-for-chunks.md) | Batch encode with `all-MiniLM-L6-v2` and aligned indices. |
| 12 | [Create Collection & Insert Data](12-create-collection-and-insert-data.md) | Qdrant collection, points, upsert, and count verification. |
| 13 | [Run First Semantic Search](13-run-first-semantic-search.md) | `query_points`, scores, payloads, and local client tips. |
| 14 | [Metadata Filters & Focused Search](14-metadata-filters-focused-search.md) | Filter by `source` before similarity ranking. |
| 15 | [Update, Delete & Persist Data](15-update-delete-and-persist-data.md) | Refresh strategies, delete by source, IDs, and local persistence. |
| 16 | [Improve Retrieval Quality](16-improve-retrieval-quality.md) | Symptoms, hybrid + rerank, evaluation set, Recall@k / Precision@k. |
| 17 | [Connect Vector Search to RAG](17-connect-vector-search-to-rag.md) | Context building, prompt template, citations, and cautions. |
| 18 | [Run Checklist & Final Revision](18-run-checklist-and-final-revision.md) | Wire chunk dicts, run commands, troubleshooting, and recap. |
