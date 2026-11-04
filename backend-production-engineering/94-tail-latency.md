# Step 94. Tail Latency

Slowest requests in a distribution—often caused by GC, lock contention, or slow dependencies.

## Why it matters

- Operators and backend engineers encounter **tail latency** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Hedged requests and timeouts trim tails but can amplify load—use carefully.

## Tip

One slow downstream can block thread pools—bulkheads help.

---

[← Prev](93-p99-latency.md) | [Index](index.md) | [Next →](95-network-partitions.md)
