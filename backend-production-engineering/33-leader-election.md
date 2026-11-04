# Step 33. Leader Election

Ensures one node in a cluster acts as coordinator for writes or scheduled work at a time.

## Why it matters

- Operators and backend engineers encounter **leader election** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Use etcd, ZooKeeper, or cloud leases with TTL and heartbeats.

## Tip

Split-brain happens if quorum and fencing are ignored.

---

[← Prev](32-replication.md) | [Index](index.md) | [Next →](34-cap-theorem.md)
