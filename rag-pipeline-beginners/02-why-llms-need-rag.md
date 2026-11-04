# Step 2. Why LLMs Need RAG

## LLM limitations

| Limitation | Explanation |
| :--- | :--- |
| Knowledge cutoff | May miss recent changes. |
| No private knowledge | Cannot see internal documents by default. |
| Hallucination | May generate unsupported information. |
| Limited context | Cannot hold every document. |
| Expensive retraining | Hard to update knowledge. |

## How RAG helps

| Benefit | Explanation |
| :--- | :--- |
| Retrieves current information | Brings in up-to-date data from external sources. |
| Securely connects private data | Can access internal documents in a controlled way. |
| Provides evidence | Answers can be supported with sources. |
| Sends only relevant chunks | Retrieves and sends only useful context to the LLM. |
| Updates documents without retraining | Knowledge can be updated by changing the documents, not the model. |

## Before / after

**LLM alone:**

```
Question → LLM → General / possibly unsupported answer.
```

**LLM + RAG:**

```
Question → RAG Pipeline → Trusted context → Grounded answer.
```

## RAG does not guarantee

- Perfect retrieval.
- Zero hallucination.
- Correct source data.
- Automatic security.

## Key takeaway

Better context improves the answer, but retrieval quality still matters.

---

[← Prev](01-rag-overview.md) | [Index](index.md) | [Next →](03-how-a-rag-pipeline-works.md)
