# Step 12. Monitor Failures

Observability: consumer group lag, error rates, micro-batch duration, DLQ depth, data freshness SLAs. Integrate Prometheus/Grafana, structured logs, and alerts when an Airflow task fails or lag grows.

## Code example

```python
# foreachBatch — push metrics
def audit_batch(batch_df, batch_id):
    invalid_rate = ...  # count quarantine / total
    if invalid_rate > 0.05:
        send_alert(f"DQ spike batch {batch_id}: {invalid_rate:.1%}")
    batch_df.write.format("delta").mode("append").save(...)

valid.writeStream.foreachBatch(audit_batch).start()
```

## Key points

- Kafka consumer lag per partition.
- Spark Streaming query progress + numInputRows.
- % of records in quarantine per batch.
- Alerts on thresholds, not just absolute counters.

## Exam tip

Interview question: «How do you know Spark streaming died?» — no checkpoint updates + growing lag.

---

[← Step 11](11-orchestrate-with-airflow.md) | [Index](index.md) | [Step 13 →](13-optimize-and-scale.md)
