# Step 10. Vector Databases

## What is a vector database?

1. Stores embedding vectors along with the original text and metadata.
2. Helps find the most similar (nearest) vectors for a given query.
3. Used in RAG to quickly retrieve relevant chunks of information.

## What is stored?

A **vector database record** combines:

- **Vector:** `[0.12, -0.03, 0.88, ...]`
- **+ Text (chunk):** `"Refunds take 5-7 days."`
- **+ Metadata:** source: policy.pdf, page: 3, section: refunds, tenant: company

## Popular vector databases

| Database | Description |
| :--- | :--- |
| **FAISS** | Local similarity-search library (by Meta). |
| **Chroma** | Simple local app for prototyping. |
| **Pinecone** | Managed cloud vector database. |
| **Weaviate / Milvus** | Popular vector database options (open source). |

## How search works

```
Query Text → Embed Query → Query Vector [0.11, 0.02, ...] → Find Nearest Neighbors (Top-K) → Retrieve Relevant Chunks
```

## Important considerations

- Scale (number of documents/vectors)
- Hosting (local vs cloud)
- Filtering (by metadata)
- Cost
- Operations (setup, maintenance, monitoring)

## Key point

- Vector database is NOT the LLM.
- It only stores vectors and metadata and performs similarity search.
- The LLM uses the retrieved chunks to generate the final answer.

## Key takeaway

Vector databases enable fast and relevant retrieval in RAG.

---

[← Prev](09-embeddings.md) | [Index](index.md) | [Next →](11-add-your-own-dataset.md)
