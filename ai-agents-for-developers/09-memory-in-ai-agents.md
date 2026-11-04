# Step 9. Memory in AI Agents

- Memory helps AI agents keep context across multiple steps and interactions.
- It is essential for multi-step tasks like code generation, debugging and project assistance.
- It improves personalization and continuity, making the agent more useful over time.

## Key point

Memory allows agents to remember past information, user preferences and project context, so they can give more relevant and consistent responses.

## Types of memory

| Type | Stores | Example |
| :--- | :--- | :--- |
| **Working memory** | Current task context (active information). | Active TODO list, current code file, ongoing task details. |
| **Short-term memory** | Recent conversation history. | Last user request, recent messages in the same session. |
| **Long-term memory** | Saved knowledge, preferences and project facts. | Coding preferences, project structure, important decisions, tech stack. |
| **Vector memory** | Embeddings of documents, code or text. | Retrieve similar docs, past code examples, error solutions. |

## Memory flow

```
User Request (Question / Task)
  → Agent (LLM + Tools)
  → Working Memory (Current Context)
  → Long-Term Store / Vector DB (Saved Knowledge)
  → Relevant Context Returned (Similar Info)
  → Final Response (Accurate & Context Aware)
```

Feedback: update memory with new information from the final response back into working memory.

## Dev examples

- Remember project repository path and structure.
- Recall testing framework used in the project.
- Store and follow coding style and conventions.
- Learn from common failure patterns and past errors.

## Memory entry example

```python
user_pref = {
    "language": "Java",
    "test_framework": "JUnit"
}
```

## When to use which

- Use **working memory** for current execution context and active task details.
- Use **long-term memory** for user preferences, project facts and important knowledge.
- Use **vector memory** for document retrieval, code search and finding similar information.

## Caution

- Stale or incorrect memory can cause wrong or irrelevant actions.
- Summarize and prune memory regularly to keep it accurate and useful.

---

[← Prev](08-tool-calling-and-action-execution.md) | [Index](index.md) | [Next →](10-rag-for-developer-agents.md)
