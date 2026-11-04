# Step 16. Pub/Sub

Publishers emit events to a topic; many subscribers receive copies without knowing each other.

## Why it matters

- Operators and backend engineers encounter **pub/sub** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Great for fan-out notifications; not a drop-in replacement for task queues with competing consumers.

## Tip

Ordering guarantees are per partition/key—document them for subscribers.

---

[← Prev](15-message-queues.md) | [Index](index.md) | [Next →](17-event-driven-architecture.md)
