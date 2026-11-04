# Step 1. Top 5 beginner agentic AI projects

**Learn agents by building small projects**

## Overview

This carousel introduces five hands-on agent projects. Each one teaches one core skill while following the same high-level agent pattern.

## The agent loop

```mermaid
flowchart LR
  G[Goal] --> D[Decide]
  D --> U[Use tool]
  U --> O[Observe]
  O --> A[Answer]
```

| Step | Meaning |
|------|---------|
| **Goal** | What the user wants done |
| **Decide** | Choose the next action (often with an LLM) |
| **Use tool** | Call an API, search documents, run code, etc. |
| **Observe** | Read tool output or environment feedback |
| **Answer** | Return a useful result to the user |

## Five projects

| # | Project | You learn |
|---|---------|-----------|
| 1 | **Weather assistant** | Tool calling |
| 2 | **PDF Q&A agent** | Basic RAG |
| 3 | **Daily task planner** | Planning |
| 4 | **Email drafting agent** | Human approval |
| 5 | **Bug triage agent** | Classification and routing |

## Summary

- **5 practical projects**
- **Python**
- **Beginner friendly**

Build them in order when possible: tool use first, then retrieval, planning, safety, and structured routing.

---

[Index](index.md) | [Next →](02-weather-assistant-agent.md)
