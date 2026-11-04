# Step 6. Clean the Data

Technical cleaning: drop critical nulls, trim strings, cast types (string → timestamp/double), normalize date and currency formats, filter empty records. This is the «silver» layer before business rules.

## Code example

```python
from pyspark.sql.functions import trim, to_timestamp, col

cleaned = (
    parsed
    .withColumn("customer_id", trim(col("customer_id")))
    .withColumn("event_ts", to_timestamp(col("event_time")))
    .filter(col("event_id").isNotNull())
    .filter(col("amount") > 0)
)
```

## Key points

- dropna(subset=['event_id','customer_id']) or mark as invalid.
- regexp_replace / trim for text fields.
- to_timestamp(event_time) with ISO-8601 format.
- Coalesce for safe default values.

## Exam tip

Difference cleaning (step 6) vs business transformation (step 7): cleaning = technical quality; business = derived metrics.

---

[← Step 5](05-parse-json-events.md) | [Index](index.md) | [Step 7 →](07-apply-business-transformations.md)
