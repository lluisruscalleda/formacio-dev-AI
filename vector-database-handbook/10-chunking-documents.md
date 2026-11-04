# Step 10. Chunking Documents

Chunking splits long documents into smaller units that can be embedded and retrieved.

## Why chunk?

- Whole document → too broad
- Focused chunks → more precise retrieval

```
Long document → [ Chunk 1 | Chunk 2 | Chunk 3 ]
```

## Important choices

- **Chunk size:** amount of text per chunk
- **Overlap:** repeated context between neighbors
- **Boundary:** words, sentences, or headings
- **Metadata:** source and chunk number

## Overlap example

- Chunk 1: words 1 – 80
- Chunk 2: words 66 – 145
- **15-word overlap** (words 66 – 80 shared)

## Simple word chunker

```python
def chunk_text(text, size=80, overlap=15):
    if overlap >= size:
        raise ValueError("overlap must be smaller")
    words = text.split()
    step = size - overlap
    return [
        " ".join(words[i:i + size])
        for i in range(0, len(words), step)
    ]
```

```python
chunks = chunk_text(document["text"])
print(len(chunks))
```

## Good chunks vs avoid

| Good chunks | Avoid |
| :--- | :--- |
| Keep one idea together | Tiny fragments |
| Include useful headings | Huge mixed-topic chunks |
| Retain source metadata | Cutting tables or code blindly |

80 words is a teaching example, not a universal best size.

## Key takeaway

Tune chunking using retrieval quality — not one magic number.

---

[← Prev](09-prepare-and-load-dataset.md) | [Index](index.md) | [Next →](11-generate-embeddings-for-chunks.md)
