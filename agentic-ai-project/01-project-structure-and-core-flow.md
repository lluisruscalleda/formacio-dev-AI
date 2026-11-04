# Step 1. Project Structure & Core Flow

## Project file structure

```
agentic-ai-project/
├── src/agent_app/
│   ├── config.py
│   ├── llm_client.py
│   ├── state.py
│   ├── planner.py
│   ├── tools.py
│   ├── executor.py
│   ├── memory.py
│   ├── rag.py
│   ├── agent.py
│   └── api.py
├── data/knowledge/
├── tests/
│   ├── test_tools.py
│   └── test_agent.py
├── .env.example
├── requirements.txt
└── main.py
```

## What each part does

| Module | Role |
|--------|------|
| **config** | Environment settings and limits |
| **llm_client** | Requests to the language model |
| **state** | Shared state across the agent lifecycle |
| **planner** | Creates the next steps or action sequence |
| **tools** | Safe external actions the agent can perform |
| **executor** | Runs tools approved by policy |
| **memory** | Stores and retrieves conversation history |
| **rag** | Private knowledge search (retrieval) |
| **agent** | Orchestrates the observe–think–act loop |
| **api** | HTTP endpoints for the application |
| **tests** | Deterministic checks for reliability |

## Core flow

```
User Query → Retrieve Context → Plan → Use Tool → Observe → Final Answer
```

Build the **smallest reliable loop** first; add memory and RAG only when needed.

---

[Index](index.md) | [Next →](02-configuration-and-model-client.md)
