# Step 8. ETL, ELT & big data pipelines

## What are ETL, ELT, and big data pipelines?

- Move and transform data from **sources** to **targets** for analytics, ML, and operations.
- Automate **extract**, **transform**, and **load** at scale.
- Essential for BI, data products, and decision support.
- Common tools: Kafka, Spark, Airflow, AWS Glue, Databricks, Snowflake.

## ETL flow (Extract → Transform → Load)

```mermaid
flowchart LR
  SRC[Sources\nDB files APIs] --> EX[Extract]
  EX --> TR[Transform\nclean join aggregate]
  TR --> LD[Load\nwarehouse BI]
```

1. **Extract** — connectors, full or incremental loads
2. **Transform** — cleansing, business rules, joins, aggregates
3. **Load** — curated tables in a **data warehouse**

## ELT flow (Extract → Load → Transform)

```mermaid
flowchart LR
  SRC[Sources] --> EX[Extract]
  EX --> LD[Load raw into\nSnowflake BigQuery lakehouse]
  LD --> TR[Transform in target\nSQL Spark]
```

Transform runs **inside** the warehouse or lakehouse using its compute.

## ETL vs ELT

| Feature | ETL | ELT |
|---------|-----|-----|
| Transform location | Staging before load | After load in target |
| Speed | Slower upfront | Faster ingest; parallel transform |
| Best for | Strict legacy quality gates | Large cloud-native volumes |
| Target | Traditional warehouse | Warehouse / lakehouse |
| Examples | Informatica, Talend, Glue ETL | Snowflake, BigQuery, Databricks |

## Big data pipeline architecture

```mermaid
flowchart TB
  DS[Data sources] --> ING[Ingestion\nKafka Kinesis files]
  ING --> PROC[Processing\nSpark Flink Glue]
  PROC --> STOR[Storage\nlake warehouse lakehouse]
  STOR --> SRV[Serving\nBI ML APIs dashboards]
  SRV --> USR[Analysts scientists apps]
```

## Batch vs real-time pipelines

| Feature | Batch pipeline | Real-time pipeline |
|---------|----------------|---------------------|
| Arrival | Scheduled batches | Continuous stream |
| Latency | Minutes to hours | Seconds or less |
| Volume | Very large per run | Medium to large sustained |
| Tools | Hadoop, Spark batch | Kafka, Spark Streaming, Flink |
| Use cases | Finance close, nightly marts | Fraud, monitoring, live KPIs |

## Tools by stage

| Stage | Examples |
|-------|----------|
| Ingestion | Kafka, Kinesis, NiFi, Airbyte, Fivetran |
| Processing | Spark, Flink, Databricks, AWS Glue |
| Lake storage | S3, ADLS, HDFS |
| Warehouse | Snowflake, BigQuery, Redshift |
| Orchestration | Airflow, Prefect, Azure Data Factory |
| Monitoring | Prometheus, Grafana, CloudWatch |

## Takeaway

**ETL** centralizes quality before load; **ELT** leverages cloud warehouse compute—pipelines combine both with **batch and stream** paths.

---

[← Prev](07-data-warehouse-vs-data-lake-vs-lakehouse.md) | [Index](index.md) | [Next →](09-data-partitioning-sharding-and-replication.md)
