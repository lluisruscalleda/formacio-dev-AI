# Step 5. Measuring Vector Similarity

Similarity metrics compare a query vector with stored vectors and rank the nearest matches.

## Cosine similarity

Compares direction / angle.

**Formula:** cos(A, B) = (A · B) / (‖A‖ ‖B‖)

Measures how similar the directions are (ignores magnitude).

Common for text embeddings.

## Dot product

Multiplies and sums components.

**Formula:** A · B = Σ Aᵢ Bᵢ

**Example:**

- A = [1, 2, 3]
- B = [4, 5, 6]
- A · B = 1×4 + 2×5 + 3×6 = **32**

Affected by direction and magnitude.

## Euclidean distance

Measures straight-line distance.

**Formula:** d(A, B) = √(Σ (Aᵢ − Bᵢ)²)

Smaller distance = closer.

## Ranking example

**Query:** "How to handle Java errors?"

Illustrative cosine scores:

| Stored chunk | Score | Rank |
| :--- | :--- | :--- |
| try-catch and exceptions | 0.91 | 1 |
| logging application errors | 0.76 | 2 |
| SQL table indexes | 0.18 | 3 |

## Top-k search

`top_k = 3` returns the three nearest candidates.

```
Query Vector → Vector Search (top_k = 3)
  → Top 1 (score: 0.91)
  → Top 2 (score: 0.76)
  → Top 3 (score: 0.18)
```

## Important

- Score scale depends on the metric and model.
- A high score is not proof that an answer is correct.
- Validate quality on your own dataset.

## Key takeaway

The metric ranks closeness; your application decides what is relevant enough.

---

[← Prev](04-how-text-becomes-an-embedding.md) | [Index](index.md) | [Next →](06-what-a-vector-database-stores.md)
