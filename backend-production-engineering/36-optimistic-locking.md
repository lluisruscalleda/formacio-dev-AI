# Step 36. Optimistic Locking

Assumes conflicts are rare: read version, update only if version unchanged at commit time.

## Why it matters

- Operators and backend engineers encounter **optimistic locking** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Common pattern: `UPDATE ... WHERE id = ? AND version = ?`.

## Tip

Retry on conflict for user-facing flows with clear messaging.

---

[← Prev](35-eventual-consistency.md) | [Index](index.md) | [Next →](37-pessimistic-locking.md)
