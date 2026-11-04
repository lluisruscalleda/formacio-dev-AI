# Step 41. Memory Leaks

Process memory grows because objects are retained unintentionally (listeners, caches, globals).

## Why it matters

- Operators and backend engineers encounter **memory leaks** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Profile heap in staging; watch RSS in production dashboards.

## Tip

In long-running services, bound cache size and unregister event handlers.

---

[← Prev](40-deadlocks.md) | [Index](index.md) | [Next →](42-garbage-collection.md)
