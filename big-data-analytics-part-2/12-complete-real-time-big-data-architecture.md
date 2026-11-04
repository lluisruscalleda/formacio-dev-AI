# Step 12. Complete real-time big data architecture

## End-to-end architecture

```mermaid
flowchart LR
  subgraph Sources
    DB[Databases]
    FL[Files logs]
    APP[Web mobile apps]
    IOT[IoT sensors]
    API[Third-party APIs]
  end
  subgraph Ingestion
    K[Kafka]
    KS[Kinesis Event Hubs]
    DMS[DMS CDC]
    GLUE[Glue batch]
  end
  subgraph Processing
    SS[Spark Structured Streaming]
    FLNK[Flink]
    KST[Kafka Streams]
    DBR[Databricks]
  end
  subgraph Storage
    LAKE[S3 ADLS GCS]
    WH[Snowflake BigQuery Redshift]
    LH[Delta lakehouse]
  end
  subgraph Serving
    BI[Power BI Tableau Looker]
    RTAPI[Real-time APIs]
    SRCH[Elasticsearch OpenSearch]
    MON[Prometheus Grafana]
    ML[ML inference]
  end
  Sources --> Ingestion --> Processing --> Storage --> Serving
```

## Data flow (real-time example)

1. **Generate** — user actions, app events, sensor readings
2. **Ingest** — Kafka, Kinesis, or Event Hubs
3. **Process** — Spark Structured Streaming: filter, enrich, aggregate
4. **Store** — raw and curated zones in lake; metrics in warehouse
5. **Serve** — live dashboards, APIs, fraud or SLA alerts

## Batch + real-time (lambda-style)

```mermaid
flowchart TB
  SRC[Transactional DB logs APIs] --> BATCH[Batch path\nSpark Databricks]
  SRC --> STREAM[Stream path\nFlink Spark Streaming]
  BATCH --> HIST[Batch layer\nhistory training]
  STREAM --> SPEED[Speed layer\ndashboards alerts]
  HIST --> LH[Delta lakehouse]
  SPEED --> LH
```

## Key components and tools

| Component | Examples |
|-----------|----------|
| Ingestion | Kafka, Kinesis, Event Hubs, DMS, Glue |
| Batch processing | Spark, Hive, Databricks, EMR |
| Stream processing | Flink, Spark Streaming, Kafka Streams |
| Data lake | S3, ADLS, GCS; Delta, Iceberg, Hudi |
| Warehouse | Snowflake, BigQuery, Redshift |
| Orchestration | Airflow, Databricks Workflows, MWAA |
| Governance | Glue Catalog, Purview, Data Catalog |
| Security | IAM, encryption, RBAC, VPC, audit logs |
| Visualization | Power BI, Tableau, Looker, Grafana |
| Monitoring | CloudWatch, Prometheus, Datadog |

## Real-world use cases

| Domain | Real-time outcome |
|--------|-------------------|
| E-commerce | Behavior analytics, recommendations |
| Finance | Fraud detection, transaction monitoring |
| IoT / manufacturing | Sensor analytics, predictive maintenance |
| Marketing | Clickstream campaigns, bid optimization |
| Logistics | Live tracking, ETA updates |

## Benefits

- Handles high **volume** and **velocity**
- Cloud **scale** and cost control
- **Low-latency** insight and alerting
- **Hybrid** batch + stream on one lakehouse
- Integrates with **ML** pipelines
- **Fault-tolerant** by design

## Example: e-commerce pipeline

```mermaid
flowchart LR
  EV[User events\nclick view purchase] --> KF[Kafka]
  KF --> S3[S3 raw events]
  KF --> STR[Spark Streaming]
  STR --> BQ[BigQuery analytics]
  STR --> PBI[Power BI live dashboard]
```

## Takeaway

Production architecture **fans in** many sources, **processes** on separate batch and stream paths, and **serves** through one governed lakehouse.

---

[← Prev](11-big-data-security-and-governance.md) | [Index](index.md) | [Next →](13-big-data-complete-revision-sheet-part-2.md)
