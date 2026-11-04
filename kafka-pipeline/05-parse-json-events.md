# Step 5. Parse JSON Events

value bytes are cast to string and deserialized with from_json and an explicit StructType. Defining the schema avoids costly inference and detects drift early. Keep Kafka metadata (topic, partition, offset) for traceability and debugging.

## Code example

```python
from pyspark.sql.functions import col, from_json
from pyspark.sql.types import (
    StructType, StructField, StringType, DoubleType
)

schema = StructType([
    StructField("event_id", StringType()),
    StructField("event_type", StringType()),
    StructField("event_time", StringType()),
    StructField("customer_id", StringType()),
    StructField("amount", DoubleType()),
    StructField("currency", StringType()),
])

parsed = (
    raw.select(
        col("key").cast("string").alias("kafka_key"),
        from_json(col("value").cast("string"), schema).alias("data"),
        col("topic"), col("partition"), col("offset"), col("timestamp"),
    ).select("kafka_key", "data.*", "topic", "partition", "offset", "timestamp")
)
```

## Key points

- CAST(value AS STRING) before from_json.
- Explicit StructType = contract with the producer.
- Flatten nested fields with select('data.*') if needed.
- Keep kafka_offset for idempotency at the sink.

## Exam tip

Sample JSON for parsing practice:

```json
{"event_id":"a1","event_type":"order_created","event_time":"2026-01-15T10:00:00Z","customer_id":"C42","amount":99.5,"currency":"EUR"}
```

---

[← Step 4](04-read-kafka-with-pyspark.md) | [Index](index.md) | [Step 6 →](06-clean-the-data.md)
