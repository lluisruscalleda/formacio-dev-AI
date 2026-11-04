# Step 6. RAG — Use Your Own Data

## rag.py — Ingest knowledge

```python
def ingest(documents, embedder, vector_db):
    chunks = []
    for doc in documents:
        chunks += split_text(
            doc,
            chunk_size=600,
            overlap=80
        )
    vectors = embedder.embed(chunks)
    vector_db.upsert(vectors, chunks)
```

- Split documents into chunks.
- `chunk_size`: tokens per chunk.
- `overlap`: keep context between adjacent chunks.
- Convert chunks to embeddings.
- Store in vector database (vectors + original text).

## rag.py — Retrieve context

```python
def retrieve(query, embedder, vector_db, k=4):
    query_vector = embedder.embed_query(query)
    matches = vector_db.search(query_vector, top_k=k)
    return [
        {"text": m.text, "source": m.source}
        for m in matches
    ]
```

- Embed the user query.
- Search for similar chunks.
- Return top-k relevant chunks with text and source metadata.

## Ingestion pipeline

```
Files (docs, PDFs, web, DB) → Parse → Chunk → Embed → Vector DB
```

## Query pipeline

```
Query → Embed → Similarity search → Top chunks → Agent (use context to answer)
```

## Prompt context (guidelines)

- Use only the supplied context.
- Cite the source.
- Say when evidence is missing.

## Metadata examples

- source (file name / URL)
- page number / section
- title / date / author
- document type

## Notes

- Chunk by meaning, not only length.
- Store source metadata.
- Evaluate retrieval separately.

## Key takeaway

RAG gives the agent **relevant evidence** — it does not guarantee correctness.

---

[← Previous](05-conversation-memory.md) | [Index](index.md) | [Next →](07-agent-loop.md)
