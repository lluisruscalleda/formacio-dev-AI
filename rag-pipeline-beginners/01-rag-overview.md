# Step 1. RAG Overview

## What is RAG?

Retrieval-Augmented Generation (RAG) combines information retrieval with a Large Language Model (LLM). It retrieves relevant information from an external knowledge base and gives it to the LLM before the answer is generated.

## Why use it?

- answers from private or updated data
- reduces unsupported answers
- adds source-based context
- no model retraining for every document update

## How RAG works

**Retrieve phase:**

```
User Question → Retriever ↔ Knowledge Base → Relevant Context
```

**Generate phase:**

```
Relevant Context → LLM → Grounded Answer
```

## Simple example

1. **Question:** "What is our refund policy?"
2. RAG finds the policy document.
3. Passes the matching paragraph to the LLM.
4. LLM answers using that paragraph.

## Common uses

- document Q&A
- customer support
- company knowledge search
- policy assistant
- code/documentation search

## Key takeaway

RAG = LLM + your external knowledge at query time.

---

[Index](index.md) | [Next →](02-why-llms-need-rag.md)
