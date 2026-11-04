# Step 12. Create a Collection & Insert Data

A collection defines how vectors are stored and compared.

## Create collection

```python
from qdrant_client.models import (
    Distance, VectorParams, PointStruct
)

if not client.collection_exists("study_notes"):
    client.create_collection(
        collection_name="study_notes",
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )
```

- **size = 384** → must match the embedding model
- **COSINE** → similarity metric
- **study_notes** → collection name

## Build points

```python
points = [
    PointStruct(
        id=i,
        vector=embeddings[i].tolist(),
        payload={
            "text": chunks[i]["text"],
            "source": chunks[i]["source"]
        }
    )
    for i in range(len(chunks))
]
```

## Upsert

```python
client.upsert(
    collection_name="study_notes",
    points=points
)
```

**What does upsert mean?**

- Insert a new ID
- Update an existing ID
- Useful for repeatable ingestion

## Verify count

```python
count = client.count(
    collection_name="study_notes",
    exact=True
).count
print(count)
```

**Output:** stored point count

## Process overview

```
Create collection → Build points → Upsert → Verify count
```

Keep vector size and embedding model consistent.

## Key takeaway

The notes are now indexed and ready for semantic search.

---

[← Prev](11-generate-embeddings-for-chunks.md) | [Index](index.md) | [Next →](13-run-first-semantic-search.md)
