# Step 40. Deadlocks

Two or more transactions wait on each other’s locks forever unless the DB detects and aborts one.

## Why it matters

- Operators and backend engineers encounter **deadlocks** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Acquire locks in a consistent global order across code paths.

## Tip

Keep transactions short; index foreign keys to reduce lock scope.

---

[← Prev](39-race-conditions.md) | [Index](index.md) | [Next →](41-memory-leaks.md)
