# Step 13. Structured Outputs for Agents

- Structured outputs make agent responses predictable, machine-readable, and easier to validate.
- They ensure the agent returns data in a defined format instead of free-form text.
- Useful for integrating agents with tools, APIs, and automated workflows.

## Key point

Structured outputs turn unpredictable agent responses into reliable, machine-readable results that can be validated and used in real applications.

## How structured outputs work (high level flow)

```
User Task (Natural Language)
  → Agent (LLM / Agent)
  → JSON Schema / Output Format
  → Validator (Schema Check)
  → App / Action (Execute)
```

## Why use structured outputs?

- Reliable parsing of agent responses.
- Fewer integration errors.
- Easier automation and tool usage.
- Safer and more controlled downstream actions.

## Common output fields (example)

| Field | Type | Example |
| :--- | :--- | :--- |
| task | string | code_review |
| priority | string | high |
| requires_human | boolean | true |
| summary | string | fix null check |

## Example — structured output (JSON)

```json
{
  "task": "bug_fix",
  "priority": "high",
  "requires_human": true,
  "summary": "Fix null pointer in payment service"
}
```

## Tip

Combine structured outputs with schema validation before executing actions.

---

[← Prev](12-practical-dev-agent-workflow.md) | [Index](index.md) | [Next →](14-guardrails-retries-and-error-handling.md)
