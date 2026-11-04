# Step 4. Apache Kafka — big data streaming

## What is Apache Kafka?

- Distributed **event streaming** platform for real-time data.
- **Publish, store, process, and consume** high-volume streams.
- **Scalable**, **fault-tolerant**, high throughput, low latency.
- Common uses: analytics, pipelines, log aggregation, monitoring, stream processing inputs.

## Kafka architecture

```mermaid
flowchart LR
  P1[Producer App 1] --> B1[Broker 1\nTopic A / B]
  P2[Producer App 2] --> B2[Broker 2\nTopic A / B]
  P3[Producer App 3] --> B3[Broker 3\nTopic A / B]
  B1 --> C1[Consumer 1]
  B2 --> C2[Consumer 2]
  B3 --> C3[Consumer 3]
```

## Key components

| Component | Description |
|-----------|-------------|
| **Producer** | Sends messages to a topic |
| **Consumer** | Reads messages from a topic |
| **Topic** | Logical channel for messages |
| **Partition** | Ordered, immutable slice of a topic |
| **Broker** | Kafka server storing topic data |
| **Consumer group** | Parallel consumers sharing load |
| **KRaft / ZooKeeper** | Cluster metadata and coordination (KRaft replaces ZooKeeper in modern clusters) |

## Topics and partitions

- Each topic splits into **partitions** for scale and parallelism.
- Messages within a partition are **ordered** and identified by **offset**.
- Producers choose partition via key hash or round-robin.

## Producer flow

```mermaid
flowchart LR
  APP[Producer application] --> SER[Serialize key + value]
  SER --> T[Topic partitions P0 P1 P2]
```

## Consumer flow

```mermaid
flowchart LR
  T[Topic partitions 0 1 2] --> CG[Consumer group]
  CG --> PROC[Process messages]
```

## Message structure

| Field | Purpose |
|-------|---------|
| **Key** (optional) | Routing / partitioning |
| **Value** | Payload (JSON, Avro, etc.) |
| **Headers** (optional) | Metadata |
| **Timestamp** | Event or producer time |

## Use cases

- Real-time ingestion from applications
- Centralized **logs and events**
- **ETL/ELT** and integration between systems
- Feeding **Spark**, **Flink**, and other stream engines
- Monitoring and operational analytics

## Takeaway

Kafka is the **durable log** between producers and stream processors—partitions and consumer groups deliver scale.

---

[← Prev](03-spark-sql-and-structured-data.md) | [Index](index.md) | [Next →](05-real-time-stream-processing.md)
