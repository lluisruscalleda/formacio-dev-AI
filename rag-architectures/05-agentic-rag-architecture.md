# Step 5. Agentic RAG architecture

## What is Agentic RAG?

Agentic RAG uses an **AI agent** to plan, choose tools, retrieve information repeatedly, and verify whether evidence is **sufficient** to answer the user's question. The agent decides **what** to search, **where** to search, and **when** to refine a query based on feedback.

## Agentic RAG architecture

```mermaid
flowchart TB
  U[User] --> Q[Question]
  Q --> P[Planner / router agent\nTask decomposition]
  P --> T[Tools — data sources]
  subgraph Tools["Tools (data sources)"]
    VDB[Vector DB\nsemantic search]
    SQL[SQL database\nstructured data]
    KG[Knowledge graph\nrelationships]
    WEB[Web / APIs\nreal-time information]
  end
  T --> EC[Evidence collector\ngather and merge]
  EC --> EV[Evaluator / critic\nrelevance, accuracy, sufficiency]
  EV --> ENO{Enough evidence?}
  ENO -->|No| RW[Rewrite query /\nchoose another tool]
  RW -->|Refined query iterate| P
  ENO -->|Yes| RG[Response generator LLM]
  RG --> OUT[Final verified answer + sources]
  P --> Tools
  Tools --> EC
```

## Agent responsibilities

| Responsibility | Role |
|----------------|------|
| **Plan** | Understand the question and break it into steps. |
| **Route** | Choose the right tools for each sub-task. |
| **Retrieve** | Gather information from multiple sources. |
| **Validate** | Check if evidence is relevant, consistent, and sufficient. |
| **Retry** | Reformulate the query or try different tools if needed. |

## Why it is powerful

- Can search **multiple sources** (databases, web, graphs)
- Makes **dynamic decisions** using an agent
- **Iteratively** retrieves and refines until good evidence is found
- Produces more **accurate, grounded, and up-to-date** answers

## Best for

- Complex research and multi-step questions
- Enterprise copilots with internal data + external data
- Assistants that need **multiple databases**, documents, and real-time information

## Risks and guardrails

| Risk | Mitigation |
|------|------------|
| Higher **latency** (multiple tool calls) | Set budgets and stop conditions |
| Increased **cost** (LLM + tool usage) | Limit retries and tool fan-out |
| **Tool errors** or unreliable sources | Validate outputs; fall back gracefully |
| **Access control** and data privacy | Enforce permissions per tool and tenant |
| Hallucinations | Validate and **cite sources** |

Use **maximum retries** / stop conditions. Validate and cite **sources** to reduce hallucinations.

## Evolution of RAG architectures

```mermaid
flowchart LR
  B[Basic RAG\nRetrieve → Generate]
  A[Advanced RAG\nBetter retrieval, reranking]
  H[Hybrid / Graph RAG\nMultiple sources, structured knowledge]
  Ag[Agentic RAG\nAgent plans, uses tools, iterative retrieval]
  B --> A --> H --> Ag
```

## Key takeaway

Agentic RAG **decides what to retrieve, where to retrieve it, and when to retry.**

---

[← Previous](04-graph-rag-architecture.md) | [Index](index.md)
