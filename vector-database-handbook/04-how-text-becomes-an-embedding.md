# Step 4. How Text Becomes an Embedding

## Embedding workflow

```
Text: Java exception handling
  → Tokenizer / Preprocessing (model prepares input)
  → Embedding Model (captures semantic patterns)
  → Vector [0.21, -0.08, 0.66, ...] (fixed-length output)
```

## Python example

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
texts = ["Java exception handling", "Python error handling"]
vectors = model.encode(texts)

print(vectors.shape)
```

**Output:** `(2, 384)`

## What does (2, 384) mean?

- **2** input sentences
- **1** vector per sentence
- **384** dimensions per vector

## Compatibility rule

**Documents:** Documents → Same embedding model → Stored vectors (e.g. `[0.21, -0.08, ...]`)

**Search:** User query → Same embedding model → Query vector (e.g. `[0.18, -0.05, ...]`)

→ **Compare similarity**

- Query and document vectors must share the **same embedding space**.
- Matching dimensions alone **does not** guarantee compatibility.

## Before choosing a model

- Language support
- Input length
- Vector dimensions
- Quality, speed and cost

## Key takeaway

Embed documents and queries with the same compatible model.

---

[← Prev](03-vectors-and-embeddings-explained.md) | [Index](index.md) | [Next →](05-measuring-vector-similarity.md)
