# Step 13. Retriever & Context Building

## Flow

```
User Query → Query Embedding → Vector DB Search → Top-K Chunks → Context Builder
```

## How the retriever works

- Converts the user query into an embedding.
- Searches the vector database for similar chunk embeddings.
- Returns the top-K most relevant chunks based on a similarity metric (e.g., cosine similarity).

## Retriever settings

- **Top-K:** The number of chunks to retrieve (e.g., 3, 5, 10).
- **Similarity threshold:** The minimum similarity score required to keep a chunk.
- **Metadata filters:** Restricts the search by attributes like document type, date range, team, or permissions.
- **Search type:** Specifies whether to use vector search (semantic) or hybrid search (vector + keyword).

## Context building

- Remove duplicate or highly similar chunks.
- Order chunks by relevance (highest similarity first).
- Include source labels or metadata with each chunk.
- Trim or summarize if needed to fit within the model's context window.

## Example context for the LLM

- **[Source 1]** Our refund policy allows returns within 30 days of purchase for unused items...
- **[Source 2]** To request a refund, go to your account settings and select "Request a refund"...

## Why the right amount of context matters

**Too little context:**

- May miss important facts.
- Can lead to incomplete or incorrect answers.

**Too much context:**

- Can add irrelevant information and noise.
- Increases token usage and cost.
- May confuse the model.

## Key takeaway

The retriever finds evidence; the context builder prepares it for the LLM.

---

[← Prev](12-similarity-search-and-retrieval.md) | [Index](index.md) | [Next →](14-prompting-the-llm-with-context.md)
