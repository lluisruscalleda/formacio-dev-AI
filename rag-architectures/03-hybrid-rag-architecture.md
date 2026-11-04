# Step 3. Hybrid RAG architecture

## What is Hybrid RAG?

Hybrid RAG combines **keyword retrieval** (lexical search) and **semantic vector retrieval** (dense search) to get the best of both approaches, improving the relevance and coverage of retrieved context.

## Hybrid RAG architecture

```mermaid
flowchart TB
  UQ[User query] --> BM25[BM25 / keyword search]
  UQ --> DV[Dense vector search]
  BM25 --> DS[(Document store\ntext index — BM25)]
  DV --> VDB[(Vector database\nembeddings)]
  DS --> FUS[Reciprocal rank fusion RRF\nor weighted merge]
  VDB --> FUS
  FUS --> RR[Reranker]
  RR --> TC[Top context]
  TC --> LLM[LLM]
  LLM --> FA[Final answer]
```

**BM25 / keyword search:** Finds exact terms, IDs, product codes, etc.

**Dense vector search:** Finds semantic meaning and similar concepts.

**Fusion:** Combines results from both searches using a fusion method.

**Reranker:** Re-ranks top documents for better relevance.

**Top context:** Most relevant documents / chunks.

## Why combine both?

| Approach | Strength |
|----------|----------|
| **BM25 (keyword)** | Exact matches for specific terms, IDs, product codes, etc. |
| **Vector search** | Meaning, context, and similar concepts even when wording differs |

## Fusion methods

**Weighted score:** Combine BM25 and vector scores using predefined weights (e.g. 0.5 BM25 + 0.5 vector).

**Reciprocal Rank Fusion (RRF):** Merge results based on rank positions from both searches.

**RRF formula** (k is a constant, usually 60):

$$
\text{RRF Score}(d) = \frac{1}{k + \text{rank}_{\text{BM25}}(d)} + \frac{1}{k + \text{rank}_{\text{Vector}}(d)}
$$

## Best for

- Technical documentation (API docs, manuals)
- Code search (functions, error messages)
- Legal text (specific terms and broader context)
- Product catalogues (IDs, names, descriptions)

## Advantages

- Better recall and more relevant results
- Combines exact matches with semantic understanding
- Works well for diverse and complex queries

## Trade-offs

- Higher latency (two parallel searches plus fusion and reranking)
- Requires tuning (weights, k value, reranker) and extra infrastructure (indexes, vector database)

## Key takeaway

Keyword precision + semantic understanding.

---

[← Previous](02-advanced-rag-architecture.md) | [Index](index.md) | [Next →](04-graph-rag-architecture.md)
