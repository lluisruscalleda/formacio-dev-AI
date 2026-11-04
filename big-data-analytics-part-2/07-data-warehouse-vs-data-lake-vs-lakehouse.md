# Step 7. Data warehouse vs data lake vs lakehouse

## What are they?

| Pattern | Definition |
|---------|------------|
| **Data warehouse** | Central store of **structured**, curated data for analytics and reporting |
| **Data lake** | Large repository for **all** data types in **raw** form |
| **Lakehouse** | Combines lake flexibility with warehouse performance and governance |

## Architecture comparison

```mermaid
flowchart TB
  subgraph DWH["Data warehouse"]
    S1[Sources] --> ETL[ETL transform + load]
    ETL --> SD[Structured optimized store]
    SD --> BI[BI reports]
  end
  subgraph LAKE["Data lake"]
    S2[Sources] --> ING[Ingest minimal transform]
    ING --> RAW[Raw structured semi unstructured]
    RAW --> ML[Exploration ML]
  end
  subgraph LH["Lakehouse"]
    S3[Sources] --> FLEX[Ingest + flexible transform]
    FLEX --> UNI[Unified raw + curated layer]
    UNI --> BOTH[BI + ML + streaming]
  end
```

## Key differences

| Feature | Data warehouse | Data lake | Lakehouse |
|---------|----------------|-----------|-----------|
| Data type | Structured | All types | All types |
| Format | Curated | Raw | Raw + curated |
| Schema | Schema-on-write | Schema-on-read | Flexible both |
| Processing | Batch ETL | Batch + streaming | Batch + streaming |
| Query performance | High | Needs processing | High when optimized |
| Scalability | Moderate | High | High |
| Cost | Higher | Lower | Balanced |
| Typical use | BI reporting | Exploration ML | BI + ML + near real-time |

## Pros and cons

**Data warehouse**

- Pros: fast SQL, trusted schema, great for dashboards
- Cons: rigid schema, cost, poor fit for raw unstructured files

**Data lake**

- Pros: cheap scale, any format, ML-friendly
- Cons: governance risk, slower ad hoc queries without curation

**Lakehouse**

- Pros: one platform for BI and ML, ACID tables on object storage
- Cons: newer stack, more tooling and skills required

## When to use what

| Scenario | Best option |
|----------|-------------|
| Traditional reporting | Data warehouse |
| Raw logs, images, videos | Data lake |
| ML exploration on diverse data | Data lake |
| Near real-time analytics | Lakehouse |
| Unified BI + ML | Lakehouse |
| Single platform strategy | Lakehouse |

## Real-world examples

| Pattern | Examples |
|---------|----------|
| Warehouse | Amazon Redshift, BigQuery, Snowflake, Azure Synapse |
| Lake | Amazon S3, ADLS, GCS, HDFS |
| Lakehouse | Databricks Delta Lake, Apache Iceberg, Apache Hudi, Microsoft Fabric |

## Takeaway

Pick **warehouse** for governed BI, **lake** for raw scale, **lakehouse** when you need both on one storage layer.

---

[← Prev](06-apache-flink-stream-processing-architecture.md) | [Index](index.md) | [Next →](08-etl-elt-and-big-data-pipelines.md)
