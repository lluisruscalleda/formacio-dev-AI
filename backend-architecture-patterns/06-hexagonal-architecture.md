# Step 6. Hexagonal architecture (ports and adapters)

## What it is

The **domain core** sits at the center with no knowledge of HTTP, SQL, or message queues. **Ports** define interfaces the domain needs; **adapters** implement those interfaces for REST, queues, databases, and third-party APIs.

## Diagram

```mermaid
flowchart TB
  REST[REST API adapter] -->|Port| CORE["Domain (core)"]
  MQ[Message queue adapter] -->|Port| CORE
  CORE -->|Port| DBAD[Database adapter]
  CORE -->|Port| EXT[External service adapter]
```

## When to use

- Domain rules are complex and must stay **testable without infrastructure**.
- You expect to **swap** databases, brokers, or UI channels over time.
- You want clear boundaries between “what the business does” and “how it is delivered.”

## Pros and cons

| Pros | Cons |
|------|------|
| High testability of core logic | More interfaces and boilerplate upfront |
| Infrastructure changes isolated | Learning curve for ports vs adapters naming |
| Works inside monoliths or services | Overkill for trivial CRUD |
| Aligns with DDD bounded contexts | Requires discipline to keep core pure |

## Real-world example

Payment rules live in `PaymentService` in the core. A **PostgreSQL adapter** implements `PaymentRepository`; later you add a **Stripe adapter** implementing `PaymentGateway` without rewriting refund logic.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **Plain domain module** (no framework imports) | Core owns **ports** (interfaces); stays infrastructure-free. |
| **Spring adapters** (`@RestController`, `@Repository`) | **Adapters** on the outside implementing port interfaces. |
| **NestJS** modules (domain + infrastructure) | Same split in TypeScript backends. |
| **Testcontainers** / in-memory fakes | Test core with fake adapters, no real HTTP or DB. |
| **Stripe SDK** / **Kafka client** as adapters | Swap payment provider or broker without touching refund rules. |

## Key point

**Ports** are owned by the domain; **adapters** are plug-in details on the outside.

---

[Index](index.md) | [← Prev](05-layered-n-tier-architecture.md) | [Next →](07-cqrs-architecture.md)
