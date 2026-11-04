# Step 37. Pessimistic Locking

Locks rows or resources up front (`SELECT FOR UPDATE`) to prevent concurrent conflicting writes.

## Why it matters

- Operators and backend engineers encounter **pessimistic locking** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Use for high-contention resources (inventory, seat booking).

## Tip

Keep lock duration short to avoid deadlocks (step 40).

---

[← Prev](36-optimistic-locking.md) | [Index](index.md) | [Next →](38-distributed-locks.md)
