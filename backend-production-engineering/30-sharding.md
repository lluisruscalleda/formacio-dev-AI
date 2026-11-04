# Step 30. Sharding

Splits data across multiple databases by a shard key so each node holds a subset of rows.

## Why it matters

- Operators and backend engineers encounter **sharding** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Choose a key with even distribution and minimal cross-shard queries.

## Tip

Resharding is painful—plan capacity and key design early.

---

[← Prev](29-read-replicas.md) | [Index](index.md) | [Next →](31-partitioning.md)
