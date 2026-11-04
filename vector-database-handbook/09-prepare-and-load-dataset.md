# Step 9. Prepare & Load Your Dataset

Start with small plain-text files so the ingestion flow stays easy to understand.

## Sample files

**data/**

- `java.txt` — exceptions, collections
- `sql.txt` — joins, indexes
- `python.txt` — functions, lists

## Good input practices

- Use UTF-8 text
- Remove empty files
- Keep meaningful headings
- Preserve the source filename
- Do not store secrets

## Load .txt files

```python
from pathlib import Path

def load_files(folder="data"):
    documents = []
    for path in Path(folder).glob("*.txt"):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            documents.append({
                "text": text,
                "source": path.name
            })
    return documents

docs = load_files()
print(len(docs))
```

**Output:** `3 documents loaded.`

## Document object

```python
{
  "text": "Java exceptions ...",
  "source": "java.txt"
}
```

- **text** → will be chunked
- **source** → saved as metadata

## Where do PDFs fit?

```
PDF → text extraction → cleanup → same chunking pipeline
```

Scanned PDFs need OCR.

Always verify extracted text before creating embeddings.

## Key takeaway

Clean text and useful source metadata make later results easier to trust.

---

[← Prev](08-mini-project-search-my-notes.md) | [Index](index.md) | [Next →](10-chunking-documents.md)
