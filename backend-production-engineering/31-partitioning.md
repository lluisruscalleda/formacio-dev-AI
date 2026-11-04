# Step 31. Partitioning

Divides one logical table into physical segments (by range, hash, or list) inside one database cluster.

## Why it matters

- Operators and backend engineers encounter **partitioning** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Time-based partitions simplify archival and pruning of old data.

## Tip

Partition pruning requires predicates on the partition key in queries.

---

[← Prev](30-sharding.md) | [Index](index.md) | [Next →](32-replication.md)
