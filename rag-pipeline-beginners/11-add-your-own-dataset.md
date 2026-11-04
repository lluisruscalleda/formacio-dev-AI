# Step 11. Add Your Own Dataset

## Ingestion flow

```
Your Files → Load & Extract Text → Clean (OCR if needed) → Split into Chunks → Add Metadata & Permissions → Create Embeddings → Store in Vector DB
```

## Steps

1. **Collect trusted files** — Gather PDFs, documents, webpages, or internal knowledge base files.
2. **Load & extract text** — Read files and extract text. Use OCR for scanned documents if needed.
3. **Clean** — Remove headers/footers, navigation text, duplicates, and fix broken text.
4. **Split into chunks** — Break text into small, meaningful chunks (e.g., 500–1000 tokens).
5. **Attach metadata and permissions** — Add useful metadata like title, team, date and set access permissions.
6. **Create embeddings** — Convert each chunk into a vector using an embedding model.
7. **Store in vector database** — Save the chunk, embedding, and metadata in a vector database.

## Example user story files

```
payments_story.pdf, onboarding_plan.docx, product_specs.pdf
  → Ingestion Pipeline → Vector Database (embeddings + metadata)
```

## Sample metadata (per chunk)

- story_id = US-123
- title = Add refund flow
- team = Payments
- date = 2024-06-10
- source = payments_story.pdf
- access = internal

## Important points

- **Re-index when source changes:** Keep your vector database updated when documents are added, removed, or modified.
- **Avoid exposing restricted docs:** Set proper permissions and do not make sensitive documents searchable by unauthorized users.

## Key takeaway

Ingestion makes your dataset searchable by meaning.

---

[← Prev](10-vector-databases.md) | [Index](index.md) | [Next →](12-similarity-search-and-retrieval.md)
