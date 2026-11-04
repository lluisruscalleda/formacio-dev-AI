# Step 3. Event-driven architecture

## What it is

Services communicate by **publishing events** to a **message broker**. Producers do not call consumers directly; subscribers (inventory, email, analytics) react when an event such as `OrderPlaced` appears.

## Diagram

```mermaid
flowchart LR
  OS[Order Service] -->|Publish event| MB[(Message Broker)]
  MB -->|OrderPlaced event| INV[Inventory Service]
  MB --> INV2[Email Service]
  MB --> AN[Analytics Service]
```

## When to use

- Many downstream actions must run after one business fact (order placed, payment captured).
- You need **loose coupling** and the ability to add consumers without changing the producer.
- Peak load is smoothed by **async processing** (queues absorb spikes).

## Pros and cons

| Pros | Cons |
|------|------|
| Decoupled producers and consumers | Harder reasoning about end-to-end flow |
| Natural fan-out to many subscribers | Event ordering, duplicates, and idempotency |
| Resilience when consumers lag temporarily | Debugging requires tracing across services |
| Fits well with microservices | Event schema evolution must be managed |

## Real-world example

**Order placed flow:** Order Service writes the order and publishes `OrderPlaced`. Inventory reserves stock, Email sends confirmation, Analytics updates dashboards — each at its own pace. Consumers use **idempotent handlers** so redelivered messages do not double-charge inventory.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **Apache Kafka** / **RabbitMQ** / **Amazon SNS+SQS** | Durable broker for publish/subscribe and fan-out to many consumers. |
| **Schema Registry** (Avro/Protobuf) | Evolve event schemas without breaking subscribers. |
| **Apache Avro** / **Protobuf** | Compact, versioned **fact** payloads (`OrderPlaced`, not ad-hoc JSON). |
| **Idempotency keys** + **Redis** / DB dedup table | Safe retries when brokers redeliver messages. |
| **OpenTelemetry** + trace context in headers | Follow one event across producer and consumers. |
| **Outbox pattern** (e.g. with **Debezium**) | Publish events reliably after the database commit. |

## Key point

Design events as **facts** (“OrderPlaced”) not commands (“SendEmail”) when possible, and make consumers safe to retry.

---

[Index](index.md) | [← Prev](02-microservices-architecture.md) | [Next →](04-serverless-architecture.md)
