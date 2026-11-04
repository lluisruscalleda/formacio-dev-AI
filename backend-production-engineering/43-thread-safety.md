# Step 43. Thread Safety

Code behaves correctly when multiple threads access shared mutable state concurrently.

## Why it matters

- Operators and backend engineers encounter **thread safety** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Prefer immutability and message passing over shared locks.

## Tip

Document which types are safe for concurrent use in your language/runtime.

---

[← Prev](42-garbage-collection.md) | [Index](index.md) | [Next →](44-backpressure.md)
