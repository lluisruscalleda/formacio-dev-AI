# Step 6. Loading & Preprocessing

## Preprocessing flow

```
Raw File → Extract Text → Remove Noise → Normalize → Add Metadata → Ready for Chunking
```

## Steps

1. **Load**
   - Extract text from PDFs, documents, webpages or databases.
2. **Clean**
   - Remove repeated headers/footers, broken characters, navigation text and duplicates.
3. **Normalize**
   - Fix whitespace, preserve headings and useful structure.
4. **Enrich**
   - Add source, page, section, tenant, date and permissions.

## Transformation example

**Before:** `PAGE 3 | COMPANY POLICY | Refunds take 5-7 days | Confidential`

**After:** `Refunds take 5-7 days.`

**Metadata:**

- source = policy.pdf
- page = 3
- access = internal

## Do not remove

- Important headings
- Meaningful tables
- IDs
- Dates
- Domain terms

## Common mistakes

- Embedding scanned PDFs without OCR
- Mixing unrelated documents
- Losing source metadata
- Keeping duplicate boilerplate

## Key takeaway

Clean text improves both embeddings and retrieval.

---

[← Prev](05-documents-and-data-sources.md) | [Index](index.md) | [Next →](07-chunking-fundamentals.md)
