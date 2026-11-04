# End-to-end Kafka data pipeline — 15 steps

Formacio study document · Flow: **Source Systems → Kafka → PySpark → SQL → Data Warehouse**

This documentation collects the content from the «End to End Kafka Data Pipeline in 15 Steps» carousel: narrative in English, technical terms and code as in the originals, key points, and exam tips.

## Numbering note

On the step 0 summary diagram, «Store in Data Lake» appears as step 10; on the detailed slides, step 10 is «Load to Data Warehouse» and Airflow orchestration is step 11. This document follows the **DETAILED** numbering (10 = DWH, 11 = Airflow). The data lake and Parquet on S3 are covered in step 13 (optimization).

## High-level flow

```mermaid
flowchart LR
  SS[Source Systems] --> K[Kafka]
  K --> PS[PySpark]
  PS --> SQL[SQL]
  SQL --> DWH[Data Warehouse]
```

Equivalent ASCII view (summary slide):

```
  Source Systems --> Kafka --> PySpark --> SQL --> Data Warehouse
       |               |           |          |            |
   produce JSON    topics/     readStream  aggregates    load BI
                   partitions   parse DQ
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Generate Data from Source Systems](01-generate-data-from-sources.md) | Applications / IoT devices generate real-time events. |
| 2 | [Send Data to Kafka](02-send-data-to-kafka.md) | Publish events to a Kafka topic. |
| 3 | [Kafka Stores Events](03-kafka-stores-events.md) | Data is stored in topics and partitions for high throughput. |
| 4 | [Read Kafka with PySpark](04-read-kafka-with-pyspark.md) | Use PySpark Structured Streaming to read data from Kafka. |
| 5 | [Parse JSON Events](05-parse-json-events.md) | Extract and parse JSON messages into structured columns. |
| 6 | [Clean the Data](06-clean-the-data.md) | Remove duplicates, handle nulls and validate data. |
| 7 | [Apply Business Transformations](07-apply-business-transformations.md) | Implement business rules using PySpark (e.g., derive columns, filter, enrich). |
| 8 | [Transform Data Using SQL](08-transform-data-using-sql.md) | Use SQL for aggregations, joins and complex business logic. |
| 9 | [Apply Data Quality Rules](09-apply-data-quality-rules.md) | Validate data (schema, types, required fields); quarantine invalid records. |
| 10 | [Load to Data Warehouse](10-load-to-data-warehouse.md) | Load processed data to the warehouse (e.g., BigQuery / Redshift / Snowflake) for analytics. |
| 11 | [Orchestrate with Airflow](11-orchestrate-with-airflow.md) | Schedule and automate the pipeline with Airflow; monitoring, alerts and retries. |
| 12 | [Monitor Failures](12-monitor-failures.md) | Monitor Kafka, Spark and Airflow; retry, alert and handle failed messages (e.g., DLQ). |
| 13 | [Optimize and Scale](13-optimize-and-scale.md) | Tune partitions, Spark and storage (e.g., Parquet on S3) for volume and cost. |
| 14 | [Security and Governance](14-security-and-governance.md) | SSL/SASL, ACLs, PII handling and compliance for a secure pipeline. |
| 15 | [Recap — Best Practices](15-recap-best-practices.md) | End-to-end recap: reliability, scalability, idempotency, monitoring and documentation. |

### Appendix

- [Full JSON example](appendix-json-example.md)
