# Step 20. Dead Letter Queues

Holds messages that failed processing after max retries so operators can inspect, fix, and replay safely.

## Why it matters

- Operators and backend engineers encounter **dead letter queues** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Alert on DLQ depth; never let poison messages spin forever in the main queue.

## Tip

Log failure reason and original payload metadata when moving to DLQ.

---

[← Prev](19-saga-pattern.md) | [Index](index.md) | [Next →](21-cron-jobs.md)
