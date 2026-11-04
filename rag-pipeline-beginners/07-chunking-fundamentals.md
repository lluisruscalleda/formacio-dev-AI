# Step 7. Chunking Fundamentals

## What is chunking?

Splitting long documents into smaller, meaningful text pieces before embedding.

## Why chunk?

- Embeddings have token limits.
- Smaller pieces allow more focused retrieval.
- Each chunk contains relevant context, improving answer quality.

## How chunking works

```
Original Document
       ↓
  Chunk 1 | Chunk 2 | Chunk 3
  (chunk size)   (overlap between adjacent chunks)
```

- **Chunk size:** length of each piece (e.g., tokens or words).
- **Overlap:** repeated text at chunk boundaries to preserve context.

## Choosing the right chunk size

- **Too small** → loses context and breaks complete ideas.
- **Too large** → may mix multiple topics, reducing relevance.
- **Overlap** → preserves context across chunk boundaries.

## Example

**Original text:** "RAG systems combine retrieval with generation to provide accurate answers."

**Chunk 1 (chunk size = 8 words):** "RAG systems combine retrieval with generation to provide"

**Chunk 2 (overlap = 3 words):** "to provide accurate answers."

## Key takeaway

Choose chunks that preserve one complete idea.

---

[← Prev](06-loading-and-preprocessing.md) | [Index](index.md) | [Next →](08-chunking-strategies.md)
