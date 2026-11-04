# Step 3. Core Components of an AI Agent

## Architecture (high level)

Central hub: **Agent brain (LLM / reasoning engine)**.

**Inputs to the agent brain:**

- **User / goal:** natural language request
- **System prompt:** defines behavior, role, and rules
- **Memory:** conversation history and context
- **Tools:** external APIs, databases, etc.
- **Knowledge / RAG:** docs, wiki, codebase, etc.

**Outputs:**

- **Output / action executor:** create ticket, send email, run command, etc.
- **Final response / action:** answer, action, recommendation

## Components

| Component | Purpose | Example |
| :--- | :--- | :--- |
| **Goal / input** | Defines the task for the agent. | "Summarize bug log" |
| **Prompt** | Sets behavior / rules for the agent. | System instructions (e.g. role, tone) |
| **Memory** | Stores conversation history and context. | Previous chat, preferences, user data |
| **Tools** | Allows the agent to take external actions. | Search API, database, email, etc. |
| **Knowledge / RAG** | Brings external facts and domain knowledge. | Docs, wiki, PDFs, codebase, etc. |
| **Executor** | Performs the final action decided by the agent. | Create ticket, send reply, run command |

## How they work together

- **Prompt** controls behavior.
- **LLM** decides what to do next.
- **Memory** keeps session context.
- **Tools** fetch live data or perform actions.
- **Retrieval** improves factual answers.

## Developer example

- **Task:** Explain why payment API failed
- **Context:** Logs + docs
- **Tool:** Log search (search error logs)
- **Output:** Root cause + suggested fix (e.g. invalid API key)

## Key point

A useful agent is not just an LLM; it is an LLM connected to context, tools, and actions.

---

[← Prev](02-ai-agent-vs-traditional-software.md) | [Index](index.md) | [Next →](04-how-an-ai-agent-works.md)
