# Step 9. Data partitioning, sharding & replication

## Definitions

| Concept | Meaning |
|---------|---------|
| **Partitioning** | Split one large table/dataset into smaller parts on a key (date, range, hash) |
| **Sharding** | Spread data across **multiple servers** for horizontal scale |
| **Replication** | Copy data to multiple nodes for availability and read scale |

## Data partitioning

- Improves query pruning, maintenance, and archival.
- Strategies: **range**, **list**, **hash**, **composite**.

Example: **orders** partitioned by month — Jan, Feb, Mar, Apr partitions each hold that month’s rows.

## Types of partitioning

| Type | How it works | Example | Use case |
|------|--------------|---------|----------|
| Range | Value ranges | Date ranges | Time series |
| List | Explicit value lists | Region US, EU | Categories |
| Hash | Hash of key | `HASH(user_id)` | Even spread |
| Composite | Multiple keys | Range + hash | Very large tables |

## Sharding

```mermaid
flowchart TB
  APP[Application] --> S1[Shard 1\nusers 1–1M]
  APP --> S2[Shard 2\nusers 1M–2M]
  APP --> S3[Shard 3\nusers 2M–3M]
```

- Each shard is a subset on a **different** database or cluster.
- Keys: `user_id`, `customer_id`, `region`, etc.

## Partitioning vs sharding

| Feature | Partitioning | Sharding |
|---------|--------------|----------|
| Scope | One database | Multiple databases/servers |
| Purpose | Performance, manageability | Horizontal scale |
| Distribution | Logical on same server | Physical across servers |
| Complexity | Lower | Higher |
| Use case | Large tables, time filters | Massive traffic and volume |

## Replication

```mermaid
flowchart LR
  PRI[Primary write] --> R1[Replica read]
  PRI --> R2[Replica read]
```

- **Synchronous** — ack after replicas confirm; strong consistency, higher latency
- **Asynchronous** — ack before replicas catch up; eventual consistency, lower latency

| Feature | Synchronous | Asynchronous |
|---------|-------------|--------------|
| Consistency | Strong | Eventual |
| Latency | Higher | Lower |
| Use case | Finance, critical writes | Read-heavy global apps |

## Real-world examples

| Concept | Examples |
|---------|----------|
| Partitioning | MySQL partitions, Hive `dt=`, BigQuery partitioned tables |
| Sharding | MongoDB sharded cluster, Cassandra, distributed user stores |
| Replication | MySQL primary-replica, Postgres streaming, Aurora multi-AZ |

## Takeaway

**Partition** inside a node for speed; **shard** across nodes for scale; **replicate** for resilience and read throughput.

---

[← Prev](08-etl-elt-and-big-data-pipelines.md) | [Index](index.md) | [Next →](10-big-data-on-cloud.md)
