# Step 1. Basic RAG architecture

## What is Basic RAG?

RAG retrieves relevant external knowledge and gives it to an LLM before generation. It reduces **hallucination** and keeps answers **grounded**.

## Two main pipelines

| Pipeline | Role |
|----------|------|
| **Indexing** | Load documents, split into chunks, create embeddings, store them in a vector database. |
| **Query** | Retrieve relevant chunks for a user question and generate an answer using an LLM. |

## Basic RAG architecture

```mermaid
flowchart TB
  subgraph Indexing["INDEXING — Build knowledge base"]
    D[Documents\nPDF, docs, web, Notion, etc.] --> CH[Chunking\nSplit into small chunks]
    CH --> EM[Embedding model\nConvert chunks to vectors]
    EM --> VE[Vector embeddings\n e.g. 0.1, 0.4, …]
    VE --> VDB[(Vector database\nStore embeddings + metadata)]
  end
  subgraph Query["QUERY — Retrieve and generate"]
    UQ[User question] --> QE[Query embedding\nQuery vector]
    QE --> SS[Similarity search\nFind relevant chunks]
    VDB -.->|Search query| SS
    SS --> TK[Top-K chunks\nRelevant context]
    TK --> QC[Question + context\nPrompt]
    QC --> LLM[LLM\nGenerate answer]
    LLM --> GA[Grounded answer]
  end
  VE -.->|Store indexing| VDB
```

## Core components

| Component | Purpose |
|-----------|---------|
| **Loader** | Load data from various sources (PDF, web, databases, etc.). |
| **Chunker** | Split documents into manageable chunks (e.g. 200–1000 tokens). |
| **Embedding model** | Convert text to vector embeddings. |
| **Vector DB** | Store embeddings with metadata for efficient similarity search. |
| **Retriever** | Find the most relevant chunks for a query. |
| **LLM** | Generate the final answer using the retrieved context. |

## Best for

- FAQs and helpdesk bots
- Document Q&A (PDFs, manuals, research papers)
- Internal knowledge bases (company data, wikis)
- Domain-specific assistants (legal, medical, technical)

## Limitations

- Weak query matching may miss relevant information
- Retrieved chunks can be irrelevant or noisy
- No reranking in basic setup
- Struggles with complex multi-step reasoning
- Performance depends on the quality of data and chunking

## Key takeaway

Retrieve first. Generate with evidence.

---

[Index](index.md) | [Next →](02-advanced-rag-architecture.md)
