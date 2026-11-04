# Step 29. Read Replicas

Copies of primary data serve read traffic while writes go to the leader.

## Why it matters

- Operators and backend engineers encounter **read replicas** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Route analytics and heavy reads to replicas; accept replication lag for those paths.

## Tip

Never assume read-your-writes on a replica without routing or sync wait.

---

[← Prev](28-connection-pooling.md) | [Index](index.md) | [Next →](30-sharding.md)
