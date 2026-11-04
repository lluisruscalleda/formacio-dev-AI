# Step 17. Build the Question-Answer Pipeline

## End-to-end flow

```
Question "What is the refund policy?" → Embed Query → Search Top-3 → Join Context → Prompt LLM → Answer + Sources
```

- Embed the user question, search for the most similar chunks, join them as context, prompt the LLM, and return an answer with sources.
- Keep the pipeline simple and modular.

## Example code (conceptual)

```python
question = "What is the refund policy?"
q = model.encode([question], normalize_embeddings=True)
q = np.asarray(q, dtype="float32")
scores, ids = index.search(q, k=3)
context = "\n\n".join(chunks[i] for i in ids[0] if i >= 0)
prompt = build_prompt(context, question)
answer = llm.generate(prompt)
```

## Important guardrails

- Return "not found" when matches are weak (e.g., top score below a threshold).
- Filter chunks by permissions before building the context.
- Include source metadata (e.g., document title, link, page, chunk id) in the answer.
- Log the retrieved chunk IDs and scores for debugging and evaluation.

## What to return

- A clear, concise answer based only on the retrieved context.
- Citations to the source documents used (title, link, page/chunk id).
- If no good match is found, return: "not found".

## Key takeaway

Retrieve first, then generate from the retrieved evidence.

---

[← Prev](16-build-the-indexing-pipeline.md) | [Index](index.md) | [Next →](18-improve-rag-results.md)
