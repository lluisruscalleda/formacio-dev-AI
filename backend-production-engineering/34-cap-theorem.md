# Step 34. CAP Theorem

During a network partition, a distributed system must choose between strong consistency (C) and availability (A) for operations.

## Why it matters

- Operators and backend engineers encounter **cap theorem** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

CP systems (many consensus stores) vs AP systems (DNS, Cassandra tunable)—design for your partition behavior.

## Tip

CAP describes partition behavior, not a excuse to skip monitoring.

---

[← Prev](33-leader-election.md) | [Index](index.md) | [Next →](35-eventual-consistency.md)
