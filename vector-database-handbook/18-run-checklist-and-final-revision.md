# Step 18. Run Checklist & Final Revision

## Connect Pages 9–12 correctly

Page 10 returns strings; Pages 11–12 need dictionaries. Build them like this after `load_files()` and `chunk_text()`:

```python
chunks = []
for doc in docs:
    for text in chunk_text(doc["text"]):
        chunks.append({
            "text": text,
            "source": doc["source"]
        })
if not chunks:
    raise ValueError("No text chunks found")
```

Then encode (Page 11), insert (Page 12), and call `client.close()`.

## Run from project root

```bash
python ingest.py
python search.py
```

Finish ingestion before opening the same local store in `search.py`. First model download needs internet.

## Common problems

| Problem | Check |
| :--- | :--- |
| Dimension mismatch | same model and vector size |
| Empty results | collection count and filter values |
| Wrong results | inspect source text and chunk quality |
| Stale chunks | remove old source records |
| Local folder locked | close the other client |
| TypeError on chunks | use dictionaries as shown above |

## Interview quick revision

- Vector = numeric representation
- Embedding model = maps content to vectors
- ANN = fast approximate neighbors
- top-k = candidate count
- RAG = retrieval plus generation
- Storing documents does not train the LLM

## Before sharing

- No secrets in files
- Restrict data access
- Back up storage
- Keep model version
- Test retrieval
- Use a server for shared production workloads

## Key takeaway

Load → Chunk → Embed → Store → Search → Evaluate

---

[← Prev](17-connect-vector-search-to-rag.md) | [Index](index.md)
