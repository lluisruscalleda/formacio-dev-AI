# Step 9. Embeddings

## What are embeddings?

- An embedding model converts text into a list of numbers (vector).
- The vector captures the semantic meaning of the text.

## Similar meanings are close

- Texts with similar meaning have vectors that are close to each other in the vector space.
- Texts with different meaning are far apart.

**Examples:**

- "reset password" → `[0.12, -0.34, 0.56, ...]`
- "change login password" → `[0.11, -0.32, 0.54, ...]`
- "banana recipe" → `[0.83, 0.21, -0.17, ...]`

In vector space, "reset password" and "change login password" sit close together; "banana recipe" is far away.

## Semantic search vs keyword search

**Keyword search:**

- Matches exact words.
- May miss relevant results with different wording.
- Example: search "reset password" might not match "change login password".

**Semantic search (using embeddings):**

- Matches based on meaning.
- Understands that similar phrases are related.
- Example: "reset password" can match "change login password" even though the exact words are different.

## Use the same embedding model

- Use the same (or compatible) embedding model to create embeddings for both documents and user queries.
- If you change the embedding model, you need to re-embed all documents.

## Key takeaway

Embeddings let the system search by meaning, not only exact words.

---

[← Prev](08-chunking-strategies.md) | [Index](index.md) | [Next →](10-vector-databases.md)
