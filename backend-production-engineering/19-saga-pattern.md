# Step 19. Saga Pattern

Coordinates a long-running business process with local transactions and compensating actions if a step fails.

## Why it matters

- Operators and backend engineers encounter **saga pattern** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```mermaid
sequenceDiagram
  participant O as Order svc
  participant P as Payment svc
  O->>P: Charge
  P-->>O: Failed
  O->>O: Compensate inventory
```

## Key point

Each step has a **compensating transaction** (e.g. cancel reservation if payment fails).

## Tip

Orchestration (central coordinator) vs choreography (events only)—pick based on visibility needs.

---

[← Prev](18-distributed-transactions.md) | [Index](index.md) | [Next →](20-dead-letter-queues.md)
