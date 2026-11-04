# Step 4. Read Kafka with PySpark

PySpark Structured Streaming reads Kafka as an unbounded source with readStream.format('kafka'). Each micro-batch gets key, value (binary), topic, partition, offset, and timestamp columns. Configure startingOffsets (earliest vs latest), maxOffsetsPerTrigger, and checkpoint location for exactly-once guarantees and memory control.

## Code example

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("orders_stream").getOrCreate()

raw = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", "kafka:9092")
    .option("subscribe", "orders_events")
    .option("startingOffsets", "earliest")
    .option("maxOffsetsPerTrigger", 10000)
    .load()
)
# Columns: key, value, topic, partition, offset, timestamp
```

## Key points

- spark-sql-kafka-0-10 package for the Kafka connector.
- startingOffsets=earliest to avoid losing initial backlog.
- maxOffsetsPerTrigger limits batch size.
- checkpointLocation required for streaming.

## Exam tip

Classic mistake: startingOffsets=latest with a topic that already has data → «I see no data». Switch to earliest or reset the checkpoint.

---

[← Step 3](03-kafka-stores-events.md) | [Index](index.md) | [Step 5 →](05-parse-json-events.md)
