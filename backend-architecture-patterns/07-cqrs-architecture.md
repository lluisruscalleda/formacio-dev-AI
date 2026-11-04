# Step 7. CQRS architecture

## What it is

**Command Query Responsibility Segregation** splits **writes** (commands that change state) from **reads** (queries that return data). Each side can have its own handlers and often **separate databases** optimized for write vs read patterns, kept in sync via events or replication.

## Diagram

```mermaid
flowchart LR
  subgraph write["Write side"]
    C1[Client] --> CMD[Command]
    CMD --> CH[Command handler]
    CH --> WDB[(Write database)]
  end
  subgraph read["Read side"]
    C2[Client] --> Q[Query]
    Q --> QH[Query handler]
    QH --> RDB[(Read database)]
  end
  WDB -.->|Event / sync| RDB
```

## When to use

- Read traffic dominates and needs **denormalized views**, search indexes, or caches.
- Write model is normalized; read model is tailored for screens or reports.
- You accept **eventual consistency** between write and read stores with clear UX for lag.

## Pros and cons

| Pros | Cons |
|------|------|
| Independent scaling of reads and writes | Two models to build and maintain |
| Optimized schemas per operation | Sync lag and conflict handling |
| Clear separation of command validation | Not needed for simple CRUD apps |
| Pairs well with event sourcing in advanced setups | Operational complexity |

## When not to use CQRS

- Small apps with uniform read/write on one aggregate.
- Strong immediate read-your-writes requirements everywhere without compensating design.
- Team lacks experience — start with a single model and split reads only when metrics demand it.

## Real-world example

An **online store**: commands go to a normalized write DB; a projector builds a **read store** (Elasticsearch or materialized views) for product search and order history. Shoppers may see search index update seconds after a new product is added.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **MediatR** (.NET) / **Axon Framework** (Java) | Separate command handlers vs query handlers in code. |
| **PostgreSQL** (write) + **Elasticsearch** / **OpenSearch** (read) | Different stores optimized for writes vs search and dashboards. |
| **Kafka** + **Kafka Streams** / **Flink** | Project write-side events into read models asynchronously. |
| **Redis** / materialized views | Fast read models for hot queries without overloading write DB. |
| **EventStoreDB** / event sourcing (optional) | Append-only write log feeding multiple read projections. |

## Key point

CQRS is about **different models for different jobs** — not about mandatory microservices or event sourcing.

---

[Index](index.md) | [← Prev](06-hexagonal-architecture.md)
