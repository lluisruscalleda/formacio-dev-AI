# Step 15. Update, Delete & Persist Data

Vector databases let you update, delete and persist your data as your documents change.

## When to update, delete or rebuild

| Change | Action |
| :--- | :--- |
| text changes | re-chunk and re-embed |
| metadata only | update payload |
| document removed | delete its points |
| model changes | rebuild compatible embeddings |

## Delete all chunks from one source

Remove all points that belong to a specific document (source), assuming an open client.

```python
from qdrant_client import models
source_filter = models.Filter(must=[
    models.FieldCondition(
        key="source",
        match=models.MatchValue(value="java.txt")
    )
])

client.delete(
    collection_name="study_notes",
    points_selector=models.FilterSelector(
        filter=source_filter
    ),
    wait=True
)
```

**Caution:** Deletion is permanent unless backed up. Confirm source before running.

## Simple refresh

```
Prepare replacement chunks → Delete old source chunks → Insert new chunks → Verify count
```

Note: This simple approach is not atomic; production systems need versioning or safe swaps.

## IDs matter

- Qdrant IDs are unsigned integers or UUIDs.
- Page 12's sequential IDs are for a first demo run; reordering files can overwrite unrelated records.
- For ongoing updates use deterministic UUIDs derived from source + chunk number, and remove obsolete chunks.

## Persistence

- `path="vector_db"` saves locally.
- Use the same working directory.
- Close clients cleanly.
- Back up data.
- Local mode is for learning, not a shared server.

## Key takeaway

Fresh data requires both upserts and cleanup of stale chunks.

---

[← Prev](14-metadata-filters-focused-search.md) | [Index](index.md) | [Next →](16-improve-retrieval-quality.md)
