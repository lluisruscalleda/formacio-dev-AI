# Step 3. Vectors & Embeddings Explained

## What is a Vector?

A vector is an ordered list of numbers.

**Example:** `[0.12, -0.34, 0.81, ...]`

Each position is one dimension.

## What is an Embedding?

An embedding is a vector created by a model to represent meaning.

Similar content usually gets nearby vectors.

## Meaning in vector space

2D illustration only:

- Cluster: **dog**, **puppy**, **pet** (near each other)
- Cluster: **car**, **vehicle** (near each other)
- Separate: **banana** (far from the above)

Real embeddings may have hundreds or thousands of dimensions.

## From words to numbers

```
Java exceptions → Embedding Model → [0.21, -0.08, 0.66, ...]
```

## Similar meaning vs different meaning

**Similar meaning:**

- car / automobile
- login issue / cannot sign in

**Different meaning:**

- car / banana
- database / rainfall

Vector values are not human-readable definitions.

## Key takeaway

Embeddings place meaning into a mathematical space where distance can be compared.

---

[← Prev](02-keyword-vs-semantic-search.md) | [Index](index.md) | [Next →](04-how-text-becomes-an-embedding.md)
