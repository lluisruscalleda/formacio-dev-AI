# Step 4. Daily task planner agent

**Project 3 • Learn planning**

## What it does

- Reads a list of daily tasks
- Finds priority and deadlines
- Estimates the required time
- Creates a simple schedule

## Example input

> Finish assignment, exercise and attend meeting at 4 PM.

## Workflow

```mermaid
flowchart LR
  T[Tasks] --> P[Prioritize]
  P --> E[Estimate time]
  E --> B[Build schedule]
  B --> C[Confirm]
```

## Core code (simplified)

```python
def planner_agent(tasks):
    priorities = rank_tasks(tasks)
    schedule = create_schedule(
        priorities
    )
    return schedule
```

## Example output

- 09:00 — Assignment
- 13:00 — Exercise
- 16:00 — Meeting

## You learn

- Planning
- Structured output
- Prioritization

## Key takeaway

Break one large goal into small, ordered actions.

---

[← Previous](03-pdf-question-answer-agent.md) | [Index](index.md) | [Next →](05-email-drafting-agent.md)
