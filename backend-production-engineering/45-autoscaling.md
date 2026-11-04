# Step 45. Autoscaling

Automatically adds or removes instances based on CPU, memory, queue depth, or custom metrics.

## Why it matters

- Operators and backend engineers encounter **autoscaling** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Scale on **work metrics** (queue lag, RPS) not CPU alone for I/O-bound services.

## Tip

Cool-down periods prevent flapping; test scale-down behavior.

---

[← Prev](44-backpressure.md) | [Index](index.md) | [Next →](46-horizontal-scaling.md)
