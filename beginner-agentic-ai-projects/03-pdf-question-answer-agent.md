# Step 3. PDF question-answer agent

**Project 2 • Learn basic RAG**

## What it does

- Upload a PDF or notes
- Break text into small chunks
- Find the most relevant chunks
- Answer only from the document

## Example question

> Which skills are mentioned in this resume?

## Workflow

```mermaid
flowchart LR
  P[PDF] --> X[Extract text]
  X --> C[Chunk]
  C --> S[Search]
  S --> A[Answer]
```

## Core code (simplified)

```python
def pdf_agent(question):
    chunks = search_pdf(question)

    return ask_model(
        question=question,
        context=chunks
    )
```

## Simple stack

- Python
- PDF reader
- Embeddings
- Vector DB
- LLM

## You learn

- Chunking
- Retrieval
- Context
- Grounded answers

## Key takeaway

Retrieve relevant text first; then ask the model to answer.

---

[← Previous](02-weather-assistant-agent.md) | [Index](index.md) | [Next →](04-daily-task-planner-agent.md)
