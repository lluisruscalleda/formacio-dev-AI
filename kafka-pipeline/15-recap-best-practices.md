# Step 15. Recap — Best Practices

Final checklist: schema first, idempotency, checkpoints, DQ with quarantine, observability, Airflow orchestration, layered security, and event contract documentation. A production pipeline is modular — Kafka transports, Spark transforms, DWH serves, Airflow coordinates.

```
Best practice stack
 [Schema Registry] [Checkpoints] [DLQ]
         \           |           /
          v          v          v
   Kafka --> Spark --> DQ --> DWH
                  ^
                  |
              [Airflow DAG]
```

## Key points

- Event contract + Schema Registry.
- Exactly-once: idempotent producer + checkpoint + MERGE.
- Bronze / Silver / Gold (medallion) as the team scales.
- Test failures: broker down, schema drift, lag spike.
- Document freshness and recovery SLAs (RTO/RPO).

## Exam tip

Quick exam review: 1 Source → 2 Producer → 3 Log → 4 readStream → 5 from_json → 6 Clean → 7 Business → 8 SQL → 9 DQ → 10 DWH → 11 Airflow → 12 Monitor → 13 Scale/S3 → 14 Security → 15 Best practices.

---

[← Step 14](14-security-and-governance.md) | [Index](index.md)
