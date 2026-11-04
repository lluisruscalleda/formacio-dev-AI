# Step 2. Send Data to Kafka

Once the event is generated, the Kafka producer serializes it (JSON, Avro with Schema Registry) and sends it to a topic via the Producer API. The key determines the partition and guarantees ordering per entity (e.g. customer_id). Configure acks=all, retries, and idempotence in production to avoid duplicates and message loss.

## Code example

```python
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=["kafka:9092"],
    acks="all",
    retries=3,
    key_serializer=lambda k: k.encode("utf-8"),
    value_serializer=lambda v: v.encode("utf-8"),
)

topic = "orders_events"
key = event["customer_id"]
value = json.dumps(event)
producer.send(topic, key=key, value=value)
producer.flush()
```

## Key points

- bootstrap.servers points to the cluster brokers.
- key = entity id → same partition → order per customer/order.
- value = JSON payload (UTF-8 bytes).
- Monitor producer error rate and latency.

## Exam tip

Remember: acks=all waits for acknowledgment from all in-sync replicas before considering the send successful.

---

[← Step 1](01-generate-data-from-sources.md) | [Index](index.md) | [Step 3 →](03-kafka-stores-events.md)
