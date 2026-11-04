# Step 16. Build the Indexing Pipeline

## Indexing flow

```
Documents (PDF files) → Chunks (text segments) → Embeddings (vectors) → FAISS + chunks.json
```

## Steps

1. **Load PDF text** — Read the content from one or more PDF files and extract text for indexing.
2. **Split into chunks** — Break the text into smaller, overlapping chunks for better retrieval.
3. **Generate embeddings** — Convert each chunk into a vector using a pre-trained embedding model.
4. **Add to FAISS index** — Store the chunk vectors in a FAISS index for fast similarity search.
5. **Save index and metadata** — Persist the FAISS index to disk and save the chunk metadata (and text) in a JSON file.

## Example code

```python
from sentence_transformers import SentenceTransformer
import faiss, numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")
chunks = split_text(document_text)
vectors = model.encode(chunks, normalize_embeddings=True)
vectors = np.asarray(vectors, dtype="float32")

index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)

faiss.write_index(index, "vector_store/index.faiss")
save_json(chunks, "vector_store/chunks.json")
```

## Key notes

- `IndexFlatIP` with normalized vectors approximates cosine similarity.
- Keep chunk order aligned with vector IDs in the index.
- Store useful metadata (e.g., source file, page number, chunk text) alongside each chunk.

## Key takeaway

Indexing prepares your documents for fast semantic retrieval.

---

[← Prev](15-basic-rag-project-setup.md) | [Index](index.md) | [Next →](17-build-the-question-answer-pipeline.md)
