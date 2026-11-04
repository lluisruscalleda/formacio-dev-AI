# RAG architectures — 5 steps

Formacio study document · Carousel: **RAG ARCHITECTURES**

This topic walks the progression from a minimal retrieve-then-generate pipeline to systems that optimize retrieval, combine lexical and semantic search, model relationships in a knowledge graph, and let an agent plan multi-step retrieval with verification. Each step adds capability—and usually complexity—so you can choose the lightest architecture that meets your quality bar.

## Evolution

```mermaid
flowchart LR
  B[Basic RAG] --> A[Advanced RAG]
  A --> H[Hybrid RAG]
  H --> G[Graph RAG]
  G --> Ag[Agentic RAG]
```

| Stage | Idea |
|-------|------|
| Basic | Index documents, embed, search, prompt the LLM. |
| Advanced | Pre/post-retrieval optimization: rewrite, filter, rerank, compress. |
| Hybrid | BM25 + dense vectors fused (e.g. RRF) for precision and semantics. |
| Graph | Entities and relationships; multi-hop traversal plus optional text chunks. |
| Agentic | Planner routes tools, collects evidence, evaluates, retries until sufficient. |

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Basic RAG architecture](01-basic-rag-architecture.md) | Indexing and query pipelines: chunk, embed, vector DB, similarity search, grounded generation. |
| 2 | [Advanced RAG architecture](02-advanced-rag-architecture.md) | Query rewrite, metadata filters, reranking, compression—before context reaches the LLM. |
| 3 | [Hybrid RAG architecture](03-hybrid-rag-architecture.md) | Parallel keyword (BM25) and dense search merged with RRF or weighted scores. |
| 4 | [Graph RAG architecture](04-graph-rag-architecture.md) | Build a knowledge graph; local vs global search; combine graph facts with text. |
| 5 | [Agentic RAG architecture](05-agentic-rag-architecture.md) | Agent plans, routes tools, iterates retrieval, validates evidence, then generates. |

Browse steps in order for architecture diagrams (Mermaid), comparison tables, and key takeaways from the carousel.
