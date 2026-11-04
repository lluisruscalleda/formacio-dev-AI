# Step 44. Backpressure

Slows producers when consumers cannot keep up—prevents unbounded queues from exhausting memory.

## Why it matters

- Operators and backend engineers encounter **backpressure** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Reactive streams, bounded channels, and HTTP 503 with retry signal backpressure.

## Tip

Measure queue depth; alert before OOM kills workers.

---

[← Prev](43-thread-safety.md) | [Index](index.md) | [Next →](45-autoscaling.md)
