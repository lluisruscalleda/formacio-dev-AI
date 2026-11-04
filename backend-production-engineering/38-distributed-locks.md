# Step 38. Distributed Locks

Mutual exclusion across processes using Redis Redlock, DynamoDB conditional writes, or etcd leases.

## Why it matters

- Operators and backend engineers encounter **distributed locks** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Locks must have TTL and fencing tokens to avoid stale lock holders writing.

## Tip

Prefer idempotent design over global locks when possible.

---

[← Prev](37-pessimistic-locking.md) | [Index](index.md) | [Next →](39-race-conditions.md)
