# Step 14. Metadata Filters & Focused Search

A filter restricts eligible records; vector similarity ranks the matches.

## Filter before rank

```
All notes (Java, SQL, Python)
  → [source = java.txt]
  → Java notes (eligible records)
  → Ranked results (by vector similarity)
```

## Add to search.py before client.close()

```python
from qdrant_client.models import (
    Filter, FieldCondition, MatchValue
)

only_java = Filter(must=[
    FieldCondition(
        key="source",
        match=MatchValue(value="java.txt")
    )
])

hits = client.query_points(
    collection_name="study_notes",
    query=qvec,
    query_filter=only_java,
    limit=3,
    with_payload=True
).points
```

## Parameter notes

- `must` = required conditions
- `source` = payload field
- `MatchValue` = exact value
- `qvec` = query vector from Page 13

## Useful metadata

| Field | Meaning |
| :--- | :--- |
| `source` | filename |
| `topic` | subject |
| `language` | content language |
| `tenant_id` | ownership scope |

**Note:** Our project currently stores text and source. Add other fields at ingestion before filtering on them.

**Security:** Enforce permissions in trusted application code. A user-selected filter is not authorization.

## Key takeaway

Search within the right data, not just the closest data.

---

[← Prev](13-run-first-semantic-search.md) | [Index](index.md) | [Next →](15-update-delete-and-persist-data.md)
