# Step 14. Guardrails, Retries and Error Handling

- **Guardrails** keep agents safe, reliable and predictable.
- They restrict unsafe actions, validate inputs and help avoid bad outputs.
- **Retries and error handling** make agents resilient to real world failures (API errors, invalid outputs, etc.).

## Key point

Good agents don't just work when things go right, they handle failures gracefully and safely.

## Retry flow (high level)

```
Task (User Request) → Tool Call (API / Function) → Success?
  → Yes → Continue (Use Result)
  → No → Retry 1 (Backoff) → Retry 2 (Backoff) → Fallback / Ask Human (After Max Retries)
```

(Retry steps loop back to the tool call.)

## Common guardrails

- **Allowed tools list** — Only let the agent use safe and approved tools.
- **Max retries** — Limit number of retries to avoid infinite loops.
- **Schema validation** — Validate tool inputs and model outputs (e.g., JSON schema).
- **Blocked commands** — Prevent dangerous operations (e.g., delete, rm -rf, system calls).
- **Confidence checks** — Verify model confidence before taking important actions.
- **Rate limits** — Avoid excessive API calls and control usage costs.

## Common errors and agent responses

| Error | Agent response |
| :--- | :--- |
| **API timeout** | Retry with exponential backoff (e.g., 2 retries). |
| **Invalid JSON output** | Regenerate with clearer instructions / stricter schema. |
| **Missing required data** | Ask user for clarification (provide what's missing). |
| **Rate limit error** | Wait and retry (with backoff) or use cached result. |
| **Risky or unsafe action** | Block and require human approval. |

## Simple pseudo-code

```python
try:
    result = tool_call(input)                  # Call the tool
except TimeoutError:                           # Retry on timeout
    result = retry(tool_call, retries=2, backoff=True)
except InvalidOutputError:                     # Regenerate on invalid output
    result = regenerate(input, schema=expected_schema)

if is_risky_action(result):
    require_approval(result)                   # Human approval for risky actions
else:
    return result                              # Use the result
```

## Tip

Good agents fail safely, not silently.

---

[← Prev](13-structured-outputs-for-agents.md) | [Index](index.md) | [Next →](15-human-in-the-loop.md)
