# Step 15. Human-in-the-Loop (HITL)

- Human-in-the-loop (HITL) means the agent asks for approval or review before important actions.
- It combines the speed of automation with human judgment and domain knowledge.
- Helps prevent mistakes, unsafe actions, and unexpected results in real-world applications.

## Key point

HITL keeps a human in the decision loop for sensitive or high-impact actions.

## Human-in-the-loop flow (high level)

```
User Request (Goal / Task)
  → Agent Draft / Plan (Proposed Action)
  → Confidence or Risk Check (Evaluate Risk)
  → Human Review (Approve / Reject)
  → Approve / Reject (Decision)
  → Execute (Perform Action)
```

## When HITL is useful?

- Deployments to production
- Code merge (PR approval)
- Payments or refunds
- Emails to customers
- Deleting data
- Access or permission changes

## Low risk vs high risk examples

| Low risk | High risk |
| :--- | :--- |
| Read files and search code | Deploy to production |
| Generate a code snippet | Merge code to main branch |
| Run tests or lint checks | Process payments or refunds |
| Create a draft email (internal) | Send emails to customers |
| Create documentation | Delete data or drop tables |
| Analyze logs and suggest fix | Change user roles or permissions |

## Simple pseudo-code

```python
# agent decides what to do based on risk
if risk_score > threshold:
    ask_human()    # wait for approval
else:
    execute()      # perform the action
```

## Note

HITL improves safety, trust, and auditability.

## Real-world example — PR assistant

```
Agent creates patch for an issue (PR with code changes)
  → Senior developer reviews the PR (Approve / Request changes)
  → CI runs (Tests, Lint, Security)
  → Merge to main (After approval)
```

---

[← Prev](14-guardrails-retries-and-error-handling.md) | [Index](index.md) | [Next →](16-building-a-coding-agent.md)
