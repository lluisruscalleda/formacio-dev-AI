# Step 95. Network Partitions

Nodes lose contact but keep running—CAP and consensus protocols decide behavior.

## Why it matters

- Operators and backend engineers encounter **network partitions** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Design split-brain prevention (quorum, fencing tokens).

## Tip

Retries during partitions can duplicate work—idempotency required.

---

[← Prev](94-tail-latency.md) | [Index](index.md) | [Next →](96-clock-skew.md)
