# Step 35. Eventual Consistency

Replicas converge to the same state over time without guaranteeing immediate reads see the latest write.

## Why it matters

- Operators and backend engineers encounter **eventual consistency** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Expose version vectors or timestamps when users must resolve conflicts.

## Tip

UI copy and product flows should tolerate brief staleness on reads.

---

[← Prev](34-cap-theorem.md) | [Index](index.md) | [Next →](36-optimistic-locking.md)
