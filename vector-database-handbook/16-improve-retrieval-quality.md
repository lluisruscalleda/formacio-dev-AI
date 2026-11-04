# Step 16. Improve Retrieval Quality

A working search is only the beginning. Test whether the right evidence is retrieved.

## Common issues

| Symptom | Improvement |
| :--- | :--- |
| Wrong topic | Improve chunks and filters |
| Exact IDs missed | Add keyword search |
| Useful result below top-k | Tune k and rerank |
| Repeated results | Deduplicate overlapping chunks |
| Old information | Refresh source records |
| Unrelated question gets matches | Use relevance checks and abstain |

## Hybrid + reranking

```
Query
  ├→ Keyword search (BM25)
  └→ Dense vector search
        → Rank fusion → Candidate set → Reranker → Final evidence
```

Conceptual extension — not implemented in our mini project.

- **Retrieval:** quickly find candidates
- **Reranking:** rescore query–candidate pairs for relevance

## Small evaluation set

- Write 10 – 20 questions
- Label expected source chunks
- Include paraphrases and unanswerable questions
- Compare settings on the same set

## Metrics

- **Recall@k** = (relevant items retrieved in top k) / (total relevant items)
- **Precision@k** = (relevant items in top k) / k (when k results returned)

## Trade-offs

- Higher k can add noise and latency
- More overlap adds storage and duplicates
- Tune on your data, not a universal score threshold

## Key takeaway

Measure retrieval quality before adding more complexity.

---

[← Prev](15-update-delete-and-persist-data.md) | [Index](index.md) | [Next →](17-connect-vector-search-to-rag.md)
