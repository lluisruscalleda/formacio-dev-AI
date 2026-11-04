# Step 13. Big Data (Part 2) — complete revision sheet

## Key concepts (quick recap)

| Term | Meaning |
|------|---------|
| Big data | Volume, velocity, variety beyond traditional systems |
| Data lake | Raw data in any format |
| Data warehouse | Structured, processed analytics store |
| Lakehouse | Lake + warehouse capabilities |
| ETL | Extract → transform → load (transform before target) |
| ELT | Extract → load → transform in target |
| Partitioning | Split datasets for faster access |
| Sharding | Distribute data across servers |
| Replication | Copies for HA and read scale |
| Governance | Quality, security, lineage, compliance |

## 5Vs of big data

| V | Meaning |
|---|---------|
| Volume | Massive scale |
| Velocity | High-speed generation |
| Variety | Structured, semi-, unstructured |
| Veracity | Trust and quality |
| Value | Actionable business insight |

## Big data pipeline (end-to-end)

```mermaid
flowchart TB
  S[Sources\nDB files APIs IoT logs] --> I[Ingestion\nKafka Kinesis Event Hubs DMS]
  I --> P[Processing\nSpark Flink Beam Hive]
  P --> ST[Storage\nlake warehouse lakehouse]
  ST --> SV[Serving\nBI APIs ML alerts]
```

## Data lake vs warehouse vs lakehouse

| Feature | Lake | Warehouse | Lakehouse |
|---------|------|-----------|-----------|
| Data type | Raw any | Structured | Raw + curated |
| Schema | Schema-on-read | Schema-on-write | Both |
| Cost | Lower | Higher | Optimized |
| Performance | Needs processing | Fast SQL | Strong when tuned |
| Use case | ML exploration | Reporting | Analytics + AI |
| Examples | S3, ADLS, GCS | Snowflake, BigQuery | Delta, Iceberg, Databricks |

## ETL vs ELT

| Feature | ETL | ELT |
|---------|-----|-----|
| Transform | Before load | After load in target |
| Speed | Slower pipeline | Faster ingest |
| Best for | Structured legacy | Large cloud volumes |
| Target | Warehouse | Lake / lakehouse |
| Examples | Informatica, Glue ETL | Snowflake, BigQuery, Databricks |

## Partitioning, sharding, replication

- **Partitioning** — range, list, hash, composite within one system
- **Sharding** — horizontal split across nodes (`user_id`, region, …)
- **Replication** — sync (strong) vs async (eventual) for HA and reads

## Cloud services (AWS / Azure / GCP)

| Layer | AWS | Azure | GCP |
|-------|-----|-------|-----|
| Ingestion | Kinesis, MSK | Event Hubs | Pub/Sub |
| Lake | S3 | ADLS Gen2 | Cloud Storage |
| Batch | EMR, Databricks | Databricks, HDInsight | Dataproc |
| Stream | Kinesis, Flink on EMR | Stream Analytics | Dataflow |
| Orchestration | Glue, MWAA | Data Factory | Cloud Composer |
| Analytics | Athena, Redshift | Synapse | BigQuery |
| Viz | QuickSight | Power BI | Looker |

## Tools and frameworks

| Category | Examples |
|----------|----------|
| Processing | Hadoop, Spark, Flink, Hive, Presto/Trino |
| Messaging | Kafka, Kinesis |
| Orchestration | Airflow |
| Storage / analytics | Snowflake, BigQuery, Redshift, Delta, Glue, Dataflow |

## Security and governance recap

| Area | Practices |
|------|-----------|
| Access | IAM, RBAC, least privilege |
| Encryption | At rest and in transit (TLS) |
| Keys | KMS, Key Vault, Cloud KMS |
| Privacy | Masking, tokenization |
| Operations | Audit logs, catalog, lineage |
| Compliance | GDPR, HIPAA, PCI DSS, SOC 2 |
| Quality | Validation, cleansing, monitoring |

## Real-world use cases

- E-commerce — behavior, recommendations
- Finance — fraud, monitoring
- IoT — sensors, predictive maintenance
- Marketing — campaign analytics
- Healthcare — analytics and research (with compliance)
- Logistics — tracking and routing

## Best practices

- Match **tool to workload** (batch vs stream vs SQL)
- Enforce **security and compliance** by default
- Govern with **catalog, lineage, ownership**
- **Optimize** storage and compute cost
- **Monitor** pipelines with alerts
- Design for **HA** and failure recovery
- **Validate** data quality upstream
- Plan **scale** for future growth

## Key takeaways

1. Big data platforms handle **volume, variety, and velocity** together.
2. Cloud provides **managed, elastic** building blocks.
3. **Lake, warehouse, and lakehouse** serve different but overlapping roles.
4. **ETL, ELT, and streaming** pipelines move data to insight.
5. **Security and governance** are non-negotiable at scale.
6. The right **architecture and tools** turn data into business value.

## Takeaway

Use this sheet to **revise Part 2** before interviews or design reviews—trace any use case from source to serving layer.

---

[← Prev](12-complete-real-time-big-data-architecture.md) | [Index](index.md)
