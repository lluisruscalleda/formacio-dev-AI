# Step 8. Mini Project — Search My Notes

**Goal:** search Java, SQL and Python notes using natural-language questions.

## Project architecture

**Ingestion:**

```
data/*.txt (java.txt, sql.txt, python.txt)
  → Load + Chunk (split text into smaller chunks)
  → Embedding Model (convert chunks to vector embeddings)
  → Qdrant Local (store vectors + metadata on disk)
```

**Query:**

```
User Question ("How to handle exceptions in Java?")
  → Query Embedding (convert question to vector embedding)
  → Top Matches (find similar chunks and return results with sources)
```

## Project structure

```
vector_notes/
├── data/
│   ├── java.txt
│   ├── sql.txt
│   └── python.txt
├── ingest.py
├── search.py
└── requirements.txt
```

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install qdrant-client sentence-transformers
```

**Windows:** `.venv\Scripts\activate`

## requirements.txt

- `qdrant-client`
- `sentence-transformers`

## Local Qdrant client

```python
from qdrant_client import QdrantClient
client = QdrantClient(path="vector_db")
```

Local mode stores data on disk; no separate server is needed for this beginner project.

## Project workflow

```
Prepare files → Run ingest.py → Run search.py → Inspect sources
```

1. **Prepare files** — Add your `java.txt`, `sql.txt`, `python.txt`.
2. **Run ingest.py** — Load, chunk and store in Qdrant.
3. **Run search.py** — Ask a natural-language question.
4. **Inspect sources** — See matching notes with file names.

## Key takeaway

Build one small pipeline first; add frameworks later.

---

[← Prev](07-how-vector-search-works-internally.md) | [Index](index.md) | [Next →](09-prepare-and-load-dataset.md)
