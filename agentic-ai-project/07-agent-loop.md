# Step 7. Agent Loop

## agent.py — Observe, decide, act

```python
from .llm_client import ask_model
from .executor import execute_tool
from .rag import retrieve

def run_agent(query: str, max_steps: int = 6):
    messages = [{"role": "user", "content": query}]
    context = retrieve(query)

    for step in range(max_steps):
        response = ask_model(
            messages + [{"role": "user", "content": f"Context: {context}"}],
            tools=TOOL_SCHEMAS
        )

        if response.stop_reason == "tool_use":
            call = get_tool_call(response)
            result = execute_tool(call.name, call.input)
            messages += tool_result_messages(call, result)
            continue

        return get_text(response)

    return "Stopped: step limit reached"
```

## Step-by-step

1. **Load relevant context** — RAG (or retrieval) for the query.
2. **Ask model for next action** — history + context + tool schemas; tool call or final answer.
3. **Validate and run tool** — check name, arguments, allow-list; execute.
4. **Add observation to messages** — tool output back into the conversation.
5. **Stop on final answer or limit** — return text or hit `max_steps`.

## Agent loop (visual)

```
OBSERVE (query, context, state)
    → THINK (model: tool or answer)
    → ACT (validate & run tool)
    → OBSERVE (tool result in messages)
    → … until FINAL ANSWER or exit
```

## Guardrails (keep it controlled)

- **max steps** — prevent infinite loops
- **tool allow-list** — restrict callable tools
- **timeout** — limit runtime
- **user approval** — before high-stakes actions
- **trace ID** — log every step

## Key takeaway

An agent is a **controlled loop** — not an unlimited autonomous process.

---

[← Previous](06-rag-own-data.md) | [Index](index.md) | [Next →](08-api-entry-point.md)
