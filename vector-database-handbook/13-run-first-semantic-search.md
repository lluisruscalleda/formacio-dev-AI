# Step 13. Run Your First Semantic Search

## Search flow

```
Question ("How do I handle errors in Java?")
  → Same embedding model (e.g. all-MiniLM-L6-v2)
  → Query vector [0.12, -0.34, ...]
  → Qdrant (vector search)
  → Ranked chunks
```

## search.py

```python
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

client = QdrantClient(path="vector_db")
model = SentenceTransformer("all-MiniLM-L6-v2")

question = "How do I handle errors in Java?"
qvec = model.encode(
    question, normalize_embeddings=True
).tolist()

hits = client.query_points(
    collection_name="study_notes",
    query=qvec, limit=3, with_payload=True
).points

for hit in hits:
    print(round(hit.score, 3), hit.payload["source"])
    print(hit.payload["text"])

client.close()
```

## Read the results

- **score:** similarity; higher = closer match
- **source:** original filename in metadata
- **text:** retrieved chunk evidence

**Illustrative example:** `0.84 | java.txt | Java uses try and catch ...`

## Remember

- Ingest first — you cannot search an empty database.
- Run from project root — ensure file paths are correct.
- Close the ingestion client — when using local storage, close ingestion before opening search to avoid file locks.
- Results are retrieved text — not AI-generated conversational answers.
- Top-k results can still include irrelevant data if similarity is low.

## Key takeaway

Embed the question, retrieve candidates, inspect the sources.

---

[← Prev](12-create-collection-and-insert-data.md) | [Index](index.md) | [Next →](14-metadata-filters-focused-search.md)
