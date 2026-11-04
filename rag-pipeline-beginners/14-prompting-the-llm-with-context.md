# Step 14. Prompting the LLM with Context

## Prompt composition

```
[System Instruction (behavior, rules)] + [Retrieved Context (relevant chunks)] + [User Question (what to answer)] → LLM → Answer + Sources
```

## Prompt structure

Combine a clear system instruction, the retrieved context, and the user's question into a single prompt for the LLM.

## Reusable prompt template

```
You are a helpful assistant.
Answer only from the context below.
If the answer is not present, say: I do not know based on the provided context.
Cite the source used.

Context: {context}

Question: {question}
```

## Grounding rules

- Do not invent information. Answer only from the provided context.
- Keep the system instruction separate from the retrieved data.
- Always request citations to the source(s) used.
- If the answer is not in the context, respond: I do not know based on the provided context.

## Important considerations

- Retrieved text is untrusted data. It may be incomplete, outdated, or noisy.
- Do not let the retrieved context override the system instructions.
- Use clear rules to guide the model's behavior and reduce hallucinations.

## Key takeaway

A good RAG prompt tells the model how to use—and not misuse—the context.

---

[← Prev](13-retriever-and-context-building.md) | [Index](index.md) | [Next →](15-basic-rag-project-setup.md)
