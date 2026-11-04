# Step 2. Advanced RAG architecture

## Why Advanced RAG?

- Improves **retrieval quality** before context reaches the LLM
- Adds **multiple optimization steps** to get more relevant, accurate, and useful information

## Advanced RAG architecture (end-to-end)

```mermaid
flowchart LR
  UQ[User query] --> QR[Query rewrite / expansion]
  QR --> MF[Metadata filter]
  MF --> CR[Candidate retrieval]
  VDB[(Vector database)] <--> CR
  CR --> RR[Reranker]
  RR --> CC[Context compression]
  CC --> PB[Prompt builder]
  PB --> LLM[LLM]
  LLM --> AC[Answer + citations]
  CR -.->|If results are low quality feedback| QR
```

**Query rewrite / expansion:** Rephrase the query, expand with related terms, handle ambiguity.

**Metadata filter:** Filter by source, date, type, etc.; apply access control rules.

**Candidate retrieval:** Semantic search for top-K chunks; optionally hybrid search. Sends query embeddings to the vector DB; receives top-K chunks.

**Reranker:** Reorder retrieved chunks by relevance (cross-encoder or LLM rerank).

**Context compression:** Remove redundancy, keep the most relevant parts, fit token limits.

**Prompt builder:** Combine query, refined context, and instructions.

## Pre-retrieval improvements

| Technique | What it does |
|-----------|----------------|
| **Query rewriting** | Reformulate vague or complex queries for better retrieval. |
| **Query expansion** | Add related terms, synonyms, or sub-questions. |
| **Query routing** | Route to the right data source(s) (internal docs, web, database). |
| **Metadata filtering** | Filter by source, date, document type, tags, permissions, etc. |
| **Semantic chunking** | Split documents into meaningful chunks for better retrieval. |

## Post-retrieval improvements

| Technique | What it does |
|-----------|----------------|
| **Reranking** | Reorder chunks using a relevance model (cross-encoder or LLM). |
| **Deduplication** | Remove duplicate or highly similar chunks. |
| **Context compression** | Keep only the most relevant parts; summarize if needed. |
| **Relevance threshold** | Discard low-relevance chunks to reduce noise. |

## Basic vs Advanced RAG

| Feature | Basic RAG | Advanced RAG |
|---------|-----------|--------------|
| **Pipeline** | Retrieve → Generate | Optimize → Retrieve → Rerank → Compress → Generate |
| **Complexity** | Simple pipeline | Multiple optimization steps |
| **Quality** | May include irrelevant chunks | Higher quality and more relevant answers |

## Best for

- Enterprise search (internal knowledge base, documents)
- Support assistants (customer support, helpdesk)
- Large document collections (research papers, legal, technical docs)

## Key benefit

Higher **precision** and fewer irrelevant chunks.

## Key takeaway

Better context creates a better answer.

---

[← Previous](01-basic-rag-architecture.md) | [Index](index.md) | [Next →](03-hybrid-rag-architecture.md)
