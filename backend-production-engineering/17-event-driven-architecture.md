# Step 17. Event-Driven Architecture

Services communicate by publishing and reacting to events instead of synchronous chains of RPC calls.

## Why it matters

- Operators and backend engineers encounter **event-driven architecture** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Design events as facts (`OrderPlaced`) not commands (`CreateOrder`) when possible.

## Tip

Add schema versioning and dead-letter handling early (steps 20, 102).

---

[← Prev](16-pub-sub.md) | [Index](index.md) | [Next →](18-distributed-transactions.md)
