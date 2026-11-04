# Step 4. How an AI Agent Works

An AI agent takes a user goal, understands it, plans steps, uses tools when needed, executes actions, observes results and gives a final answer.

## Seven-step flow

1. **Receive task** — Get user request / goal; understand context.
2. **Understand intent** — Analyze task; identify key entities; detect required outcome.
3. **Plan next step** — Break task into smaller steps; decide approach.
4. **Choose tool / no tool** — Decide if a tool is needed; select the right tool (e.g. search, code, API, DB).
5. **Execute action** — Run the action (tool call or internal step); handle errors if any.
6. **Observe result** — Review output; check if goal is achieved; decide next step.
7. **Return final answer** — Summarize findings; provide solution / next steps; format response for user.

## Agent loop (Think → Act → Observe)

Agents work in a loop of thinking, taking action, observing results and repeating until they can provide a final answer.

```
Goal (User Request)
  → Think (Plan / Reason)
  → Act (Use Tools)
  → Observe (Check Result)
  → Think again (Refine Plan)  [loop may repeat until enough information is collected]
  → Final Answer (Return to User)
```

## Practical example: Debug failed API test

Example of how an AI agent can debug a failing API test using multiple steps and tools.

**Input:** Test login API is failing.

**Workflow:**

- **Read test error** — Check error logs; understand failure message; identify failing assertion.
- **Check logs** — Look at application logs; find related errors; check timestamps and stack trace.
- **Compare with API docs** — Verify request format (URL, body, headers); check expected response; look for changes in API spec.
- **Identify root cause** — Match error with logs and docs; find the actual issue (e.g. wrong payload, auth, schema change).
- **Suggest fix / retry steps** — Provide code fix or configuration change; suggest re-run steps; mention further checks if needed.

## Why this flow matters

- Helps solve multi-step tasks.
- Reduces guessing.
- Makes tool usage systematic.
- Supports autonomous workflows.

## Tip

Good agents reason in small steps and verify results before answering.

---

[← Prev](03-core-components-of-an-ai-agent.md) | [Index](index.md) | [Next →](05-prompts-roles-and-instructions.md)
