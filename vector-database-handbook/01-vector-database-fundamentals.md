# Step 1. Vector Database Fundamentals

## What is a Vector Database?

A vector database stores numerical representations called **embeddings**. It retrieves items that are similar in **meaning**, not only exact words.

## Why do we need it?

- Semantic search
- Document Q&A / RAG
- Recommendations
- Image or product similarity
- Fast search across millions of vectors

## Basic workflow

```
Text / Image (User input)
  → Embedding Model (converts input into a numerical representation)
  → Vector [0.18, -0.42, ...] (a high-dimensional vector / embedding)
  → Vector Database (stores and indexes vectors with metadata)
  → Similar Results (returns items that are semantically similar)
```

## Traditional DB vs Vector DB

| Traditional Database | Vector Database |
| :--- | :--- |
| Stores rows / fields | Stores vectors + metadata |
| Exact match / filters | Meaning-based similarity |
| SQL / indexes | Nearest-neighbor search |

## Core terms

- **Embedding:** numerical meaning
- **Vector:** ordered list of numbers
- **Metadata:** source, topic, date
- **Similarity:** how close two vectors are
- **Top-k:** best k matches

## Example: Semantic search

- **Query:** "How do I reset my password?"
- **Result:** "Steps to recover login credentials."

Vector DB finds items with similar meaning.

## Key takeaway

Vector DB finds items with similar meaning.

---

[Index](index.md) | [Next →](02-keyword-vs-semantic-search.md)
