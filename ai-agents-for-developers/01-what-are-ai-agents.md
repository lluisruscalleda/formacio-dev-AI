# Step 1. What Are AI Agents?

## What are AI agents?

- AI agent = software system that can understand a goal, reason about it, and take actions.
- It uses an LLM or reasoning engine plus tools, memory, and instructions.
- Unlike a normal chatbot, an agent can decide next steps.
- It can fetch data, call APIs, search docs, or trigger workflows.
- **Goal:** move from answering to acting.

## Key ideas

- Goal-driven
- Reasoning
- Tool use
- Memory
- Action

## Why developers should learn agents?

- Build coding assistants and automation tools.
- Analyze logs, bugs, and test failures faster.
- Connect LLMs with APIs, DBs, and internal systems.
- Useful in backend, QA, DevOps, and support workflows.

## Basic agent flow

```
User Goal (Natural Language or Request)
  → AI Agent (LLM + Tools + Memory)
  → Think / Reason (Plan next steps, choose tools)
  → Use Tool or Memory (APIs, DBs, Search, Files, etc.)
  → Action / Answer (Complete task or return result)
```

### Example flow: Find why API test failed

```
Find why API test failed
  → Read logs (Use log tool)
  → Check docs (Search documentation)
  → Suggest fix (Explain issue + provide solution)
```

## Chatbot vs assistant vs agent

| Type | What it does | Key characteristics | Example use case |
| :--- | :--- | :--- | :--- |
| **Chatbot** | Mostly answers questions. | Simple Q&A; no tool use (or very limited) | Answer general questions about a topic. |
| **Assistant** | Helps with tasks and context. | Uses context and memory; can follow instructions | Summarize a document, write code, or explain logs. |
| **Agent** | Plans, uses tools, and takes actions. | Goal-driven; can use multiple tools; decides next steps | Find and fix a failed test by reading logs, searching docs, and suggesting a solution. |

## Tip

A strong agent = clear goal + right context + right tools.

---

[Index](index.md) | [Next →](02-ai-agent-vs-traditional-software.md)
