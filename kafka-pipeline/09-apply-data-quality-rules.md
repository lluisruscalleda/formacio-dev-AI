# Step 9. Apply Data Quality Rules

Validate ranges, required fields, allowed values, and duplicates. Invalid records go to quarantine/DLQ without stopping the stream. Measure % invalid per batch and alert if it exceeds a threshold.

## Code example

```python
from pyspark.sql.functions import current_timestamp, lit

rules = (
    col("event_id").isNotNull()
    & col("amount").between(0.01, 100000)
    & col("currency").isin(["EUR", "USD", "GBP"])
)
valid = enriched.filter(rules)
invalid = enriched.filter(~rules).withColumn("dq_reason", lit("rule_failure"))

# Escriu valid → silver; invalid → quarantine (pas 10/13)
```

## Key points

- filter + exceptAll to separate valid vs invalid.
- dropDuplicates(['event_id']) with watermark if needed.
- dq_reason and error_timestamp columns on quarantine.
- Contract testing between producer and consumer.

## Exam tip

Memorize three destinations: valid → silver/DWH; recoverable → flag + reconciliation; invalid → DLQ with Kafka offset.

---

[← Step 8](08-transform-data-using-sql.md) | [Index](index.md) | [Step 10 →](10-load-to-data-warehouse.md)
