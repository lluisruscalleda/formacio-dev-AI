# Step 5. Email drafting agent

**Project 4 • Learn human approval**

## What it does

- Understands the email purpose
- Creates a professional draft
- Shows the draft to the user
- Sends only after approval

## Example user request

> Write a leave request for tomorrow.

## Workflow

```mermaid
flowchart LR
  R[User request] --> W[Write draft]
  W --> V[Review]
  V --> Q{Approve?}
  Q -->|Yes| S[Send]
  Q -->|No| E[Edit]
  E --> V
```

## Core code (simplified)

```python
def email_agent(instruction):
    draft = create_email(instruction)

    if get_user_approval(draft):
        return send_email(draft)

    return draft
```

## You learn

- Human-in-the-loop
- Safe actions
- Confirmation

## Safety note

Never send an email automatically without clear user approval.

## Key takeaway

The agent prepares the action; the user stays in control.

---

[← Previous](04-daily-task-planner-agent.md) | [Index](index.md) | [Next →](06-bug-triage-agent.md)
