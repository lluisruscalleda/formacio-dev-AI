# Step 1. Big Data Analytics Part 2 — overview

## What Part 2 covers

This series builds on big data fundamentals with **modern ingestion, stream and batch processing, unified storage, and consumption** for analytics and ML.

## End-to-end flow

```mermaid
flowchart LR
  subgraph Sources["Data ingestion"]
    F[Files & logs]
    S[Streaming events]
    D[Databases]
  end
  subgraph Engines["Processing frameworks"]
    K[Apache Kafka]
    SP[Apache Spark]
    FL[Apache Flink]
  end
  Store[(Data lake / lakehouse)]
  subgraph Out["Data consumption"]
    BI[Analytics & BI]
    RPT[Reports]
    ML[Machine learning]
  end
  Sources --> Engines --> Store --> Out
```

| Stage | Role |
|-------|------|
| **Ingestion** | Collect batch files, CDC, APIs, IoT, and live event streams. |
| **Processing** | Kafka for durable streaming; Spark and Flink for batch and low-latency computation. |
| **Storage** | Lake for raw and curated data; warehouse and lakehouse for governed analytics. |
| **Consumption** | Dashboards, APIs, alerts, and model features fed from the same platform. |

## Topics in this course

| # | Focus |
|---|--------|
| 2–3 | Apache Spark (core execution + Spark SQL) |
| 4–6 | Kafka, stream processing concepts, Apache Flink |
| 7–8 | Warehouse vs lake vs lakehouse; ETL/ELT pipelines |
| 9 | Partitioning, sharding, replication |
| 10–11 | Cloud big data stacks; security and governance |
| 12–13 | Reference architecture and revision sheet |

## Takeaway

Part 2 connects **sources → streaming/batch engines → lakehouse storage → analytics and ML**—the pattern most production big data platforms follow.

---

[Index](index.md) | [Next →](02-apache-spark-advanced-concepts.md)
