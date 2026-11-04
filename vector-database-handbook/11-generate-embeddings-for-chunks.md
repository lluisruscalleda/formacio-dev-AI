# Step 11. Generate Embeddings for Chunks

Convert every chunk into a vector using the same model chosen for queries.

```
Chunks → Batch Encode → 384-D Vectors → Ready for Storage
```

## Embedding code

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_texts = [item["text"] for item in chunks]
embeddings = model.encode(
    chunk_texts,
    normalize_embeddings=True
)

print(embeddings.shape)
# Output: (number_of_chunks, 384)
```

## Why batch encode?

- Less overhead
- Better throughput
- Consistent processing

## Keep data aligned

- `chunks[0]` ↔ `embeddings[0]`
- `chunks[1]` ↔ `embeddings[1]`
- `chunks[2]` ↔ `embeddings[2]`

The index position connects each vector to its text and metadata.

## For every chunk store

- Stable ID
- Embedding vector
- Original chunk text
- Source filename
- Topic / page when available

## Model change rule

- If the embedding model changes, re-embed the documents and queries.
- Do not mix incompatible embedding spaces.

`normalize_embeddings=True` is useful when using cosine similarity.

## Key takeaway

One chunk produces one vector plus its traceable metadata.

---

[← Prev](10-chunking-documents.md) | [Index](index.md) | [Next →](12-create-collection-and-insert-data.md)
