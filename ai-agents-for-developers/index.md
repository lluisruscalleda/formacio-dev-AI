# AI agents for developers — 18 steps

Formacio study document · Carousel: **AI AGENTS FOR DEVELOPERS**
This topic covers what AI agents are, how they differ from traditional software, core components (prompts, tools, memory, RAG), planning and tool calling, multi-agent workflows, coding and PR agents, guardrails, human-in-the-loop, and production evaluation. Slide text is in English; steps link in order with no image assets.

## Agent loop

```mermaid
flowchart LR
  G[Goal] --> T[Think]
  T --> A[Act]
  A --> O[Observe]
  O --> T
  O --> F[Final answer]
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [What Are AI Agents?](01-what-are-ai-agents.md) | Goal-driven systems: LLM + tools + memory vs chatbots and assistants. |
| 2 | [AI Agent vs Traditional Software](02-ai-agent-vs-traditional-software.md) | Rules vs reasoning; when to use each; notify-customer example. |
| 3 | [Core Components of an AI Agent](03-core-components-of-an-ai-agent.md) | Prompt, memory, tools, RAG, executor around the agent brain. |
| 4 | [How an AI Agent Works](04-how-an-ai-agent-works.md) | Seven-step flow, think–act–observe loop, API test debug example. |
| 5 | [Prompts, Roles and Instructions](05-prompts-roles-and-instructions.md) | System / developer / user layers and prompt structure. |
| 6 | [Tools in AI Agents](06-tools-in-ai-agents.md) | Search, API, DB, code, and action tools; calling flow. |
| 7 | [Planning and Task Decomposition](07-planning-and-task-decomposition.md) | Linear, iterative, and tree plans; sample bug-fix plan. |
| 8 | [Tool Calling and Action Execution](08-tool-calling-and-action-execution.md) | Dev tools (`file_reader`, `shell_runner`, `git_tool`) and safety. |
| 9 | [Memory in AI Agents](09-memory-in-ai-agents.md) | Working, short-term, long-term, and vector memory types. |
| 10 | [RAG for Developer Agents](10-rag-for-developer-agents.md) | Five-step RAG pipeline and sources for project knowledge. |
| 11 | [Multi-Agent Systems](11-multi-agent-systems.md) | Planner, coder, reviewer, tester collaboration. |
| 12 | [Practical Dev Agent Workflow](12-practical-dev-agent-workflow.md) | Issue → patch → tests → summary with human review. |
| 13 | [Structured Outputs for Agents](13-structured-outputs-for-agents.md) | JSON schema, validation, and integration-friendly fields. |
| 14 | [Guardrails, Retries and Error Handling](14-guardrails-retries-and-error-handling.md) | Allowed tools, backoff retries, error response table. |
| 15 | [Human-in-the-Loop](15-human-in-the-loop.md) | Risk-based approval; low vs high risk actions; PR assistant. |
| 16 | [Building a Coding Agent](16-building-a-coding-agent.md) | Repo tools, workflow, signup validation example. |
| 17 | [Debugging and PR Review Agents](17-debugging-and-pr-review-agents.md) | Logs, diffs, security and quality checks before merge. |
| 18 | [Evaluation, Observability and Production Checklist](18-evaluation-observability-and-production-checklist.md) | Metrics, monitoring, checklist, and final takeaway. |
