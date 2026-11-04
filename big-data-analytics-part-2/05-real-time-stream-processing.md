# Step 5. Real-time stream processing

## What is stream processing?

- Process data **continuously** as it arrives instead of waiting for batch windows.
- Data is not stored long-term before computation; results are produced with **low latency**.
- Examples: clickstreams, IoT telemetry, logs, payments, fraud signals, recommendations.

## Batch vs stream processing

| Feature | Batch processing | Stream processing |
|---------|------------------|-------------------|
| Data | Finite, stored datasets | Infinite, live streams |
| Timing | Periodic (hourly, daily) | Continuous |
| Latency | High (minutes to hours) | Low (seconds or milliseconds) |
| Use cases | Reports, historical analysis | Live dashboards, alerts, fraud |
| Examples | Hive, Spark batch | Kafka, Spark Streaming, Flink |

## Stream processing architecture

```mermaid
flowchart LR
  SRC[Sources\napps IoT logs DB] --> K[Kafka ingestion]
  K --> ENG[Stream engine\nSpark Streaming / Flink]
  ENG --> OUT[DB dashboards alerts data lake]
```

## Event time vs processing time

| | Processing time | Event time |
|---|-----------------|------------|
| **Meaning** | When the engine processes the record | When the event occurred at the source |
| **Accuracy** | Simple but skewed by delays | Better for real-world analytics |
| **Late data** | Not modeled | Handled with watermarks and windows |

## Windowing

Group unbounded streams into finite chunks for aggregations:

| Window type | Behavior |
|-------------|----------|
| **Tumbling** | Fixed size, non-overlapping |
| **Sliding** | Fixed size, overlapping |
| **Session** | Dynamic gaps based on inactivity |

## Stateful vs stateless

| Stateless | Stateful |
|-----------|----------|
| No memory between events | Keeps counts, sessions, aggregates |
| Each event independent | Uses history for results |
| Filter, map | Windowed sums, session tracking |

## Spark Structured Streaming

- Built on Spark SQL engine; **DataFrame/Dataset** API for streams.
- **Exactly-once** with checkpointing (supported sinks).
- Sources: Kafka, files, sockets; **same API** as batch.

## Example: word count from Kafka

```scala
val input = spark.readStream
  .format("kafka")
  .option("kafka.bootstrap.servers", "localhost:9092")
  .option("subscribe", "test-topic")
  .load()

val words = input.selectExpr("CAST(value AS STRING)")
  .as[String].flatMap(_.split(" "))
  .groupBy("value").count()

words.writeStream
  .outputMode("complete")
  .format("console")
  .start()
```

## Takeaway

Stream processing trades **batch simplicity** for **timeliness**—choose event time and windows when correctness matters.

---

[← Prev](04-apache-kafka-big-data-streaming.md) | [Index](index.md) | [Next →](06-apache-flink-stream-processing-architecture.md)
