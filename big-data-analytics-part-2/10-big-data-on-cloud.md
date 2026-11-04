# Step 10. Big data on cloud

## What is big data on cloud?

- Store, process, and analyze large datasets on **AWS, Azure, or GCP**.
- **Elastic**, pay-as-you-go, **managed** services instead of owning data centers.
- Supports batch, streaming, and interactive analytics.

## High-level architecture

```mermaid
flowchart LR
  SRC[Sources\nDB files streams APIs logs] --> ING[Ingestion\nKinesis Event Hubs Pub/Sub DMS]
  ING --> STOR[Storage\nS3 ADLS GCS]
  STOR --> PROC[Processing\nEMR Databricks Dataproc Beam]
  PROC --> AN[Analytics\nAthena Redshift Synapse BigQuery]
  AN --> VIZ[Visualization\nQuickSight Power BI Looker]
```

## Key cloud services

| Layer | AWS | Azure | GCP |
|-------|-----|-------|-----|
| Ingestion | Kinesis, MSK | Event Hubs | Pub/Sub |
| Storage (lake) | S3 | ADLS Gen2 | Cloud Storage |
| Processing (batch) | EMR, Databricks | Databricks, HDInsight | Dataproc |
| Processing (stream) | Kinesis, MSK, Flink on EMR | Stream Analytics, Databricks | Dataflow (Beam) |
| Orchestration | Glue, MWAA | Data Factory | Cloud Composer |
| Query & analytics | Athena, Redshift | Synapse | BigQuery |
| Visualization | QuickSight | Power BI | Looker |

## Pipeline examples

**Batch (ETL)**

`Sources → Glue ingest → S3 raw/processed → EMR/Databricks → Athena/Redshift`

**Streaming**

`Events → Kinesis/Event Hubs → Spark/Flink/Databricks → S3/ADLS → live dashboards`

## Advantages and use cases

| Advantages | Use cases |
|------------|-----------|
| Elastic scale | BI and reporting |
| Pay for use | Real-time dashboards |
| Managed ops | ML and AI features |
| HA and durability | Log and clickstream analysis |
| Integrated analytics | Fraud detection, multi-source lakes |

## Data lake vs warehouse on cloud

| Feature | Cloud data lake | Cloud data warehouse |
|---------|-----------------|----------------------|
| Data types | Structured, semi-, unstructured | Structured curated |
| Schema | Schema-on-read | Schema-on-write |
| Cost | Lower storage | Higher compute/storage |
| Performance | Needs curation for speed | Optimized SQL |
| Use case | Exploration, ML raw zones | BI and KPIs |

## Processing frameworks on cloud

| Framework | AWS | Azure | GCP | Best for |
|-----------|-----|-------|-----|----------|
| Hadoop | EMR | HDInsight | Dataproc | Batch |
| Spark | EMR, Databricks | Databricks | Dataproc | Batch + stream |
| Flink | Kinesis Analytics, EMR | Stream Analytics | Dataflow | Real-time |
| Hive | EMR | HDInsight | Dataproc | SQL on lake |
| Presto/Trino | Athena | Synapse SQL | BigQuery | Interactive SQL |

## Example: e-commerce analytics on AWS

```mermaid
flowchart LR
  WEB[Website clickstream] --> KIN[Kinesis]
  KIN --> S3[S3 data lake]
  KIN --> EMR[EMR Spark]
  EMR --> QS[QuickSight dashboards]
```

Outcomes: real-time behavior analysis, recommendations, scalable history, self-serve BI.

## Takeaway

Cloud big data maps each **pipeline layer** to managed services—mix lake storage with warehouse SQL and stream processors as needed.

---

[← Prev](09-data-partitioning-sharding-and-replication.md) | [Index](index.md) | [Next →](11-big-data-security-and-governance.md)
