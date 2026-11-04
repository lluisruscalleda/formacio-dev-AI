# Step 42. Garbage Collection

Runtime reclaims unused memory automatically (JVM, Go, .NET)—tuning affects latency pauses.

## Why it matters

- Operators and backend engineers encounter **garbage collection** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Watch GC pause times alongside P99 latency (steps 93–94).

## Tip

Avoid allocating in hot loops when profiling shows GC pressure.

---

[← Prev](41-memory-leaks.md) | [Index](index.md) | [Next →](43-thread-safety.md)
