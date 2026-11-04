# Step 10. RAG for Developer Agents

- **RAG** stands for Retrieval-Augmented Generation.
- The agent retrieves relevant knowledge from external sources (docs, codebase, wikis, etc.) before answering.
- Useful when project documentation or codebase details matter for accurate and up-to-date responses.

## Key point

RAG helps developer agents give accurate, context-aware answers using your own documents and code.

## RAG flow

```
Question (Developer Query)
  → Search / Retriever ← Knowledge Base / Documents (Project Docs, Codebase, API References, Wiki / Confluence)
  → Top Relevant Chunks (Chunk 1, Chunk 2, Chunk 3, …)
  → LLM / Agent (with context)
  → Answer (Accurate & Context-Aware)
```

## Why dev agents need RAG?

- Access to internal project documentation.
- Look up API references and usage examples.
- Understand codebase structure and specific modules.
- Find runbooks, troubleshooting guides, and best practices.
- Help with onboarding and answering project-specific questions.

## RAG pipeline (5 steps)

1. **Collect documents** (docs, code, wikis, etc.).
2. **Chunk text** into smaller pieces (e.g., 500–1000 tokens).
3. **Create embeddings** for each chunk.
4. **Store embeddings** in a vector database.
5. **Retrieve relevant chunks** and generate answer using LLM / agent.

## Good sources for RAG

| Source | Useful for |
| :--- | :--- |
| Documentation | Product docs, internal docs, design docs |
| Code comments | Function/class explanations, usage examples |
| Wiki / Confluence | Architecture notes, onboarding guides |
| Past tickets | Real issues, solutions, edge cases |

## Example (simple RAG usage)

```python
# Developer query
query = "How does payment retry work?"

# Retrieve relevant documents
retrieved = search_docs(query)

# Generate answer using agent with context
answer = agent(query, context=retrieved)
print(answer)
```

## Tip

Good chunking (right size) and clean metadata (file name, section, tags, etc.) help retrieve more relevant information and improve answer quality.

---

[← Prev](09-memory-in-ai-agents.md) | [Index](index.md) | [Next →](11-multi-agent-systems.md)
