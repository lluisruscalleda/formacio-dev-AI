# Step 18. Improve RAG Results

## Common problems and improvements

| Problem | Improvement |
| :--- | :--- |
| Wrong chunks retrieved | Use better chunking and metadata. |
| Exact terms missed | Use hybrid search (keyword + vector). |
| Best chunk ranked low | Use a reranker. |
| Ambiguous question | Use query rewriting. |
| One query misses evidence | Use multi-query retrieval. |
| Duplicate context | Use deduplication. |
| Long context | Use compression. |

## Improved RAG pipeline

```
Query → Rewrite Query → Hybrid Retrieve → Rerank → Filter → Context → LLM
```

## Tune in this order

1. **Data quality** — Clean, relevant and up-to-date content.
2. **Chunking** — Use appropriate chunk size and metadata.
3. **Retrieval** — Combine keyword and vector search.
4. **Reranking** — Use a reranker to prioritize the most relevant chunks.
5. **Prompt** — Give clear instructions and context.
6. **Model** — Choose a capable model for the task.

## Important note

- A larger or more advanced LLM cannot find information that is not retrieved.
- If the relevant content is missing from retrieval, increasing model size or improving the prompt will not fix it.

## Key takeaway

Improve retrieval before increasing model size or prompt complexity.

---

[← Prev](17-build-the-question-answer-pipeline.md) | [Index](index.md) | [Next →](19-evaluation-and-production-basics.md)
