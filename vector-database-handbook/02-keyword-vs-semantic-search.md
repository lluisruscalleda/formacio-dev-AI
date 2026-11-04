# Step 2. Keyword Search vs Semantic Search

Keyword search matches words. Semantic search compares meaning.

## Keyword search

**Query:** `forgot password`

**Results:**

- `forgot password guide` ✓
- `reset login credentials` — may be missed

**Characteristics:**

- Exact terms matter
- Fast and predictable
- Good for IDs, codes and names

## Semantic search

**Query:** `forgot password`

**Results:**

- `reset login credentials` ✓
- `recover account access` ✓

**Characteristics:**

- Understands related meaning
- Handles synonyms and paraphrases
- Uses embeddings

## Comparison

| Aspect | Keyword | Semantic |
| :--- | :--- | :--- |
| Matches | Words | Meaning |
| Works well for | Exact terms | Natural questions |
| Main limitation | Vocabulary mismatch | Can return related but wrong items |
| Typical method | Inverted index / BM25 | Vector similarity |

## Hybrid search

```
User Query
  ├→ Keyword Search (lexical / BM25)
  └→ Vector Search (semantic / embeddings)
        → Merge + Rerank → Final Results (more relevant)
```

## Example

**Query:** `Java error handling`

**Can retrieve:** `try, catch and exceptions` (even if the exact words are not used)

## Key takeaway

Use keyword search for exactness, semantic search for meaning, and hybrid search for both.

---

[← Prev](01-vector-database-fundamentals.md) | [Index](index.md) | [Next →](03-vectors-and-embeddings-explained.md)
