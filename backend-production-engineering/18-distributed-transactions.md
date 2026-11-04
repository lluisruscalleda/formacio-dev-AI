# Step 18. Distributed Transactions

Attempts to keep data consistent across multiple services or databases in one atomic unit—hard at scale.

## Why it matters

- Operators and backend engineers encounter **distributed transactions** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Two-phase commit (2PC) is fragile across unreliable networks; prefer sagas for most microservice flows.

## Tip

Ask whether you need **strong** cross-service consistency or can accept eventual consistency.

---

[← Prev](17-event-driven-architecture.md) | [Index](index.md) | [Next →](19-saga-pattern.md)
