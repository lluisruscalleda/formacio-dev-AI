# Step 15. Message Queues

Buffers work between producers and consumers so systems can decouple, absorb spikes, and process asynchronously.

## Why it matters

- Operators and backend engineers encounter **message queues** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Choose at-least-once vs exactly-once semantics deliberately; both have operational cost.

## Tip

Visibility timeout and consumer ack model define when a message becomes visible again.

---

[← Prev](14-idempotency.md) | [Index](index.md) | [Next →](16-pub-sub.md)
