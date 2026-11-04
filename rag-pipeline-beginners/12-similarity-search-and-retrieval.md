# Step 12. Similarity Search & Retrieval

## Retrieval flow

```
User Query "Refund policy?" → Convert to Vector → Vector Search in Index → Ranked Chunks
  1. chunk A
  2. chunk B
  3. chunk C
```

## Steps

1. **Query to vector**
   - Convert the user's query into a vector using the same embedding model used for documents.
2. **Search in vector database**
   - Compare the query vector with stored document/chunk vectors using a similarity metric.
3. **Similarity metric**
   - Cosine similarity measures the closeness in direction between vectors.
   - Higher cosine similarity is often more similar (depends on implementation).
   - Other distance metrics like Euclidean distance or dot product can also be used.
4. **Retrieve top-K chunks**
   - Return the top-K most similar chunks along with optional metadata.

## Choosing top-K

- Too low: may miss important context.
- Too high: can introduce irrelevant chunks and add noise.

## Similarity threshold

- Use a minimum similarity score to filter out weak matches.
- Helps keep only relevant chunks for the next step.

## Metadata filters

- Apply filters like team, date range, document type or permissions.
- Ensures only authorized and relevant content is retrieved.

## Key takeaway

Retrieve relevant, authorized chunks before asking the LLM.

---

[← Prev](11-add-your-own-dataset.md) | [Index](index.md) | [Next →](13-retriever-and-context-building.md)
