# Step 27. N+1 Queries

One query loads a list, then N additional queries load related rows—classic ORM performance trap.

## Why it matters

- Operators and backend engineers encounter **n+1 queries** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Fix with joins, `IN (...)` batch loads, or dataloaders in GraphQL.

## Tip

Enable SQL logging in staging to catch N+1 before production.

---

[← Prev](26-query-optimization.md) | [Index](index.md) | [Next →](28-connection-pooling.md)
