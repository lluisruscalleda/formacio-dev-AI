# Step 4. Core RAG Components

## Component responsibilities

| Component | Responsibility |
| :--- | :--- |
| **Document Loader** | reads PDF, Word, web, CSV or database content. |
| **Text Cleaner** | removes noise and normalizes text. |
| **Text Splitter** | divides documents into chunks. |
| **Embedding Model** | converts text into numerical vectors. |
| **Vector Database** | stores vectors, text and metadata. |
| **Retriever** | finds relevant chunks. |
| **Prompt Builder** | combines instructions, context and question. |
| **LLM** | generates the answer. |
| **Output Layer** | returns answer and source references. |

## RAG architecture

**Ingestion flow:**

```
Data Sources (PDF, Word, Web, CSV, Database) → Ingestion Pipeline → Vector Database
```

**Query flow:**

```
User Question → Retriever ↔ Vector Database → Prompt Builder → LLM → Answer
```

## Framework vs component

- **LangChain / LlamaIndex:** orchestrate the RAG pipeline and provide tools to connect components.
- **FAISS / Chroma / Pinecone:** search and store vectors for similarity search.
- **Embedding models:** create numerical vectors from text.
- **LLM:** generate text based on the provided context and question.

## Key takeaway

RAG is a pipeline of replaceable components — not one single model.

---

[← Prev](03-how-a-rag-pipeline-works.md) | [Index](index.md) | [Next →](05-documents-and-data-sources.md)
