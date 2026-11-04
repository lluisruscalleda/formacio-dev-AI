# Step 8. Chunking Strategies

## Strategy comparison

| Strategy | How it works | Pros / Cons |
| :--- | :--- | :--- |
| **Fixed-size** | Split text into fixed number of tokens/characters. | • Simple and fast.<br>• May split important ideas across chunks. |
| **Recursive** | Recursively split using paragraphs, then sentences, then smaller units. | • Good default strategy.<br>• Preserves more context than fixed-size. |
| **Sentence / Paragraph** | Split by natural language units like sentences or paragraphs. | • Keeps natural and coherent units.<br>• May create uneven chunk sizes. |
| **Semantic** | Split when the meaning changes (using embeddings or similarity). | • Creates more meaningful chunks.<br>• Can be computationally heavier. |
| **Structure-aware** | Use document structure like headings, pages, code blocks, sections, etc. | • Respects document layout and hierarchy.<br>• Often gives the best results. |

## Document hierarchy

```
Heading → Major section or topic
   ↓
Paragraph → Group of related sentences
   ↓
Sentence → Smallest meaningful unit
```

## Tuning checklist

1. **Test different chunk sizes** (e.g., 100, 300, 500 tokens).
2. **Try chunk overlap** (e.g., 10–20%).
3. **Measure retrieval quality** (are the right chunks retrieved?).
4. **Measure answer quality** (on real user queries).

## Note

- There is no universal best chunk size.
- Choose the strategy and size based on your data and use case.

## Key takeaway

Structure-aware chunks often retrieve clearer context.

---

[← Prev](07-chunking-fundamentals.md) | [Index](index.md) | [Next →](09-embeddings.md)
