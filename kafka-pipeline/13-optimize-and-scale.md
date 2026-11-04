# Step 13. Optimize and Scale

Increase Kafka partitions and Spark executors, tune maxOffsetsPerTrigger, compact files, write partitioned Parquet to S3 (data lake) for cost and performance, and use cluster auto-scaling. This is where overview-slide «store Parquet to S3» optimization fits (data lake).

```
Scale levers
 Kafka partitions  ---->  Spark executors
 maxOffsetsPerTrigger -->  batch latency
 S3 Parquet partitions -->  prune scans (data lake)
```

## Code example

```python
(
    valid.writeStream
    .format("parquet")
    .option("path", "s3://company-datalake/orders/")
    .partitionBy("event_date")
    .option("checkpointLocation", "s3://checkpoints/orders_v2/")
    .trigger(processingTime="1 minute")
    .start()
)
```

## Key points

- Align Spark partitions ≈ Kafka partitions.
- PartitionBy('year','month','day') on Parquet.
- Z-order / compaction on Delta/Lakehouse.
- Separate ingest vs query (BI) clusters.

---

[← Step 12](12-monitor-failures.md) | [Index](index.md) | [Step 14 →](14-security-and-governance.md)
