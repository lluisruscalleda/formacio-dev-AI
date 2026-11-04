# Agentic AI project — 9 steps

Formacio study document · Carousel: **AGENTIC AI PROJECT**
Build a minimal agent app: config and model gateway, state and planning, safe tools, memory, RAG, bounded agent loop, FastAPI, tests and evaluation.

## Core flow

```mermaid
flowchart LR
  Q[User query] --> R[Retrieve context]
  R --> P[Plan]
  P --> T[Use tool]
  T --> O[Observe]
  O --> A[Final answer]
```

ASCII equivalent:

```
User Query → Retrieve Context → Plan → Use Tool → Observe → Final Answer
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Project structure & core flow](01-project-structure-and-core-flow.md) | Repo layout, module roles, end-to-end flow |
| 2 | [Configuration & model client](02-configuration-and-model-client.md) | Settings from env; single `ask_model` gateway |
| 3 | [State & planning](03-state-and-planning.md) | `AgentState` and goal → short executable steps |
| 4 | [Tools & safe execution](04-tools-and-safe-execution.md) | Tool registry, schemas, validate before run |
| 5 | [Conversation memory](05-conversation-memory.md) | Bounded deque memory; what to keep vs avoid |
| 6 | [RAG — own data](06-rag-own-data.md) | Ingest, chunk, embed, retrieve with metadata |
| 7 | [Agent loop](07-agent-loop.md) | Observe–think–act loop with guardrails |
| 8 | [API entry point](08-api-entry-point.md) | FastAPI `/ask`, uvicorn, production checklist |
| 9 | [Testing, evaluation & run](09-testing-evaluation-and-run.md) | pytest, metrics beyond accuracy, build order |

Text-only guide (no embedded images). Start with the smallest reliable loop; add memory and RAG when needed.
