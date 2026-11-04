# Step 10. Load to Data Warehouse

The final analytic layer receives clean, aggregated data: Snowflake, BigQuery, Redshift, or analytic PostgreSQL. Structured Streaming writes with writeStream.format('jdbc') or S3 staging + COPY. MERGE/upsert for idempotency when events are replayed.

## Code example

```python
(
    valid.writeStream
    .format("parquet")  # o jdbc / delta / snowflake
    .option("path", "s3://datalake/gold/orders/")
    .option("checkpointLocation", "s3://checkpoints/orders/")
    .outputMode("append")
    .trigger(processingTime="30 seconds")
    .start()
)

# DWH load (batch): MERGE INTO fact_orders USING staging ...
```

## Key points

- Mode append vs complete vs update depending on aggregation.
- Partition by ingestion date in the DWH.
- Natural keys (event_id) for MERGE.
- Separate optional raw bronze from gold in the DWH.

## Exam tip

On the visual summary, step 10 sometimes says «Data Lake»; here step 10 is DWH load as on the detailed slides.

---

[← Step 9](09-apply-data-quality-rules.md) | [Index](index.md) | [Step 11 →](11-orchestrate-with-airflow.md)
