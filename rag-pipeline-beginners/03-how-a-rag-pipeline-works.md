# Step 3. How a RAG Pipeline Works

## A. Indexing phase (before questions)

1. **Collect documents** from different sources (PDF, web pages, database, etc.).
2. **Load and clean** the documents (remove noise, unwanted content).
3. **Split documents** into smaller chunks.
4. **Create embeddings** for each chunk using an embedding model.
5. **Store the chunk vectors** along with metadata in a vector database.

**Indexing flow:**

```
PDF ──┐
Web ──┼──→ Loader → Cleaner → Chunker → Embedding Model → Vector Database
DB  ──┘
```

## B. Query phase (for every question)

1. **User asks a question.**
2. **Create an embedding for the query** using the same (or compatible) model.
3. **Search for similar chunks** in the vector database.
4. **Build a context** from the top relevant chunks.
5. **Pass the context and question** to an LLM to generate an answer.

**Query flow:**

```
Question → Query Embedding → Vector Search → Top-K Chunks → Prompt + LLM → Answer
```

## Important notes

- Documents are embedded during the indexing phase.
- The query is embedded during the retrieval phase.
- Use the same or compatible embedding model for both documents and queries.

## Key takeaway

Index once, retrieve and generate for every query.

---

[← Prev](02-why-llms-need-rag.md) | [Index](index.md) | [Next →](04-core-rag-components.md)
