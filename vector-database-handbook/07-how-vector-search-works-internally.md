# Step 7. How Vector Search Works Internally

The database finds vectors nearest to the query vector.

## Search flow

```
Query text: "machine learning notes"
  → Embedding model (text → vector)
  → Query vector: [0.21, -0.47, ...]
  → Vector index (e.g. HNSW, IVF, etc.)
  → Top-k records: chunk_023, chunk_017, chunk_042, ...
```

## Exact search

- Compares the query with every stored vector.
- Can return the true nearest neighbors.
- Cost grows as the collection grows.

Compare with every vector in the collection.

## Approximate search (ANN)

- Searches a promising subset.
- Much faster at large scale.
- May trade a little recall for speed.

Explore a promising area near the query.

## HNSW — beginner view

Layers (conceptual):

- **Upper layer:** long jumps (sparse graph)
- **Middle layer:** fewer candidates
- **Base layer:** nearby vectors (dense graph)

**Steps:**

1. Start at an entry point.
2. Move to a closer neighbor.
3. Repeat across layers.
4. Return the nearest candidates.

## Summary

| Method | Speed | Accuracy | Best for |
| :--- | :--- | :--- | :--- |
| Exact | Slower at scale | Exact | Small data / evaluation |
| ANN | Fast | Approximate | Large collections |

**Recall:** measures how many true relevant neighbors were retrieved.

## Key takeaway

ANN indexes make large-scale vector search practical.

---

[← Prev](06-what-a-vector-database-stores.md) | [Index](index.md) | [Next →](08-mini-project-search-my-notes.md)
