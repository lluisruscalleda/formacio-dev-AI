# RAG pipeline for beginners — 20 steps

Formacio study document · Carousel: **RAG Pipeline for Beginners**
This topic walks through retrieval-augmented generation from concepts to a small local project: indexing documents, semantic retrieval, prompting with context, evaluation, and production basics. Slide text is in English; steps link in order with no image assets.

## High-level flow

```mermaid
flowchart TB
  subgraph Index["Indexing phase (when documents change)"]
    S[Sources] --> L[Load and clean]
    L --> C[Chunk]
    C --> E[Embed]
    E --> V[(Vector database)]
  end
  subgraph Query["Query phase (every question)"]
    Q[User question] --> QE[Query embedding]
    QE --> R[Similarity search]
    V --> R
    R --> CB[Context builder]
    CB --> P[Prompt + LLM]
    P --> A[Answer and sources]
  end
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [RAG Overview](01-rag-overview.md) | RAG combines retrieval with an LLM using external knowledge at query time. |
| 2 | [Why LLMs Need RAG](02-why-llms-need-rag.md) | Limits of standalone LLMs and how RAG adds current, private, cited context. |
| 3 | [How a RAG Pipeline Works](03-how-a-rag-pipeline-works.md) | Index-once vs retrieve-and-generate for every question. |
| 4 | [Core RAG Components](04-core-rag-components.md) | Loaders, splitters, embeddings, vector DB, retriever, prompt, LLM, output. |
| 5 | [Documents & Data Sources](05-documents-and-data-sources.md) | Common file types, metadata, and data quality for traceable chunks. |
| 6 | [Loading & Preprocessing](06-loading-and-preprocessing.md) | Extract, clean, normalize, and enrich text before chunking. |
| 7 | [Chunking Fundamentals](07-chunking-fundamentals.md) | Why and how to split documents with size and overlap. |
| 8 | [Chunking Strategies](08-chunking-strategies.md) | Fixed, recursive, semantic, and structure-aware splitting. |
| 9 | [Embeddings](09-embeddings.md) | Vectors for semantic search; same model for docs and queries. |
| 10 | [Vector Databases](10-vector-databases.md) | Storing vectors, text, and metadata; top-K nearest neighbors. |
| 11 | [Add Your Own Dataset](11-add-your-own-dataset.md) | End-to-end ingestion from files to vector store with permissions. |
| 12 | [Similarity Search & Retrieval](12-similarity-search-and-retrieval.md) | Query vectors, metrics, top-K, thresholds, and filters. |
| 13 | [Retriever & Context Building](13-retriever-and-context-building.md) | Retriever settings and assembling evidence for the LLM. |
| 14 | [Prompting the LLM with Context](14-prompting-the-llm-with-context.md) | Templates, grounding rules, and safe use of retrieved text. |
| 15 | [Basic RAG Project Setup](15-basic-rag-project-setup.md) | Folder layout, dependencies, and a small PDF-first workflow. |
| 16 | [Build the Indexing Pipeline](16-build-the-indexing-pipeline.md) | Load PDFs, chunk, embed, and persist FAISS plus chunk metadata. |
| 17 | [Build the Question-Answer Pipeline](17-build-the-question-answer-pipeline.md) | Embed questions, retrieve, prompt, and return answers with sources. |
| 18 | [Improve RAG Results](18-improve-rag-results.md) | Hybrid search, reranking, query rewrite, and tuning order. |
| 19 | [Evaluation & Production Basics](19-evaluation-and-production-basics.md) | Retrieval and answer metrics, test sets, latency, security, ops. |
| 20 | [Full Pipeline Recap](20-full-pipeline-recap.md) | End-to-end indexing and query recap; evaluate; improve retrieval first. |
