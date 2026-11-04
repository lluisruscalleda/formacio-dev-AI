# Step 3. Kafka Stores Events

Kafka persists messages in a distributed log per topic. Each topic is split into parallelizable partitions; replicas provide high availability. Consumers read via offsets — Kafka does not delete the message when it is consumed (configurable retention). This enables historical reprocessing and decouples producers from consumers.

```
Topic: orders_events
Partition 0: [o0][o1][o2]...
Partition 1: [o0][o1]...
Partition 2: ...
     ^
     | consumers track offset per group
```

## Code example

```bash
# kafka-topics.sh (illustratiu)
# kafka-topics --create --topic orders_events \
#   --partitions 6 --replication-factor 3

# Estructura conceptual per missatge:
# [topic][partition][offset] -> bytes (key, value, timestamp)
```

## Key points

- Topic = logical channel (orders, payments, clicks).
- Partitions = parallelism; more partitions → higher consumer throughput.
- Replication factor ≥ 3 in production.
- Retention (time or size) defines how far back you can replay.

## Exam tip

Typical question: «What happens if a consumer crashes?» — resume from the last committed offset (consumer group).

---

[← Step 2](02-send-data-to-kafka.md) | [Index](index.md) | [Step 4 →](04-read-kafka-with-pyspark.md)
