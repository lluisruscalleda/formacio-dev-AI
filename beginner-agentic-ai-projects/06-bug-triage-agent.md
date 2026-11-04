# Step 6. Bug triage agent

**Project 5 • Learn classification and routing**

## What it does

- Reads the bug title and description
- Identifies the probable category
- Assigns priority
- Suggests the responsible team
- Produces a short summary

## Example input

> Payment succeeds but order remains pending.

## Workflow

```mermaid
flowchart LR
  B[Bug report] --> A[Analyse]
  A --> C[Category]
  C --> P[Priority]
  P --> T[Assign team]
```

## Core code (simplified)

```python
def bug_agent(bug):
    category = classify_bug(bug)
    priority = find_priority(bug)

    return {
        "category": category,
        "priority": priority,
        "summary": summarize(bug)
    }
```

## Example output

- **Category:** Backend
- **Priority:** High
- **Assign to:** Payments team

## You learn

- Classification
- Structured JSON
- Intelligent routing

## Key takeaway

A small useful agent can save repetitive manual triage work.

---

[← Previous](05-email-drafting-agent.md) | [Index](index.md)
