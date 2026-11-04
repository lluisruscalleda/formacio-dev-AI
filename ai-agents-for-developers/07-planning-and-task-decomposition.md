# Step 7. Planning and Task Decomposition

- Planning means breaking a large goal into smaller, executable steps.
- It helps agents avoid random actions and stay focused on the goal.
- Useful for coding, debugging, and research tasks.

## Key point

A good plan turns a complex task into clear, executable steps for the agent.

## How planning works

```
User Goal (Natural Language)
  → Planner (LLM / Agent)
  → Task List (Ordered Steps)
  → Tool / LLM Execution (Run Each Step)
  → Check Result (Validate)
  → Final Answer (Solution / Summary)
```

## Common planning strategies

| Strategy | Idea | Example |
| :--- | :--- | :--- |
| **Linear plan** | Fixed step-by-step plan from start to finish. | read issue → inspect file → patch code |
| **Iterative plan** | Revise and update plan after each step or result. | run tests → inspect failure → retry with new plan |
| **Tree plan** | Explore multiple branches or subgoals in parallel. | front end work, backend work, database setup (different branches) |

## Sample plan

**Goal:** Fix login bug

1. Read error log
2. Find auth service file
3. Reproduce issue
4. Patch validation logic
5. Run tests
6. Summarize fix

## Why it matters

- Reduces hallucination and random actions
- Improves traceability (we know what was done)
- Easier to retry or modify failed steps
- Clearer and more reliable execution

## Real dev use

- Release checklist agent (setup, build, test, deploy)
- Bug-fix agent (find, analyze, patch, test)
- Repository analysis agent (summarize structure, find key files)

## Tip

Keep plans short and verifiable.

---

[← Prev](06-tools-in-ai-agents.md) | [Index](index.md) | [Next →](08-tool-calling-and-action-execution.md)
