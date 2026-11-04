# Backend architecture patterns — 7 steps

Formacio study document

These steps explain common ways to structure backend systems: deployment shape (monolith, microservices, serverless), communication style (event-driven), and code organization (layered, hexagonal, CQRS). Each step includes a diagram, when to use the pattern, tradeoffs, a concrete example, and **top technologies** tied to that pattern’s key point. Text and Mermaid only — no image assets.

## Pattern landscape

```mermaid
flowchart TB
  subgraph deploy["Deployment & boundaries"]
    M[Monolith]
    MS[Microservices]
    SL[Serverless]
  end
  subgraph comm["Communication"]
    ED[Event-driven]
  end
  subgraph structure["Code structure"]
    L[Layered N-tier]
    H[Hexagonal]
    C[CQRS]
  end
  deploy --> comm
  structure --> deploy
```

Patterns often combine — for example microservices with event-driven messaging, or hexagonal modules inside a monolith.

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Monolith architecture](01-monolith-architecture.md) | Single deployable app with modules sharing one database. |
| 2 | [Microservices architecture](02-microservices-architecture.md) | Independent services behind an API gateway, each with its own data store. |
| 3 | [Event-driven architecture](03-event-driven-architecture.md) | Producers publish events; consumers react asynchronously via a broker. |
| 4 | [Serverless architecture](04-serverless-architecture.md) | Functions triggered by HTTP or cloud events; minimal server management. |
| 5 | [Layered (N-tier) architecture](05-layered-n-tier-architecture.md) | Presentation, business, and data layers with clear downward dependencies. |
| 6 | [Hexagonal architecture](06-hexagonal-architecture.md) | Domain core with ports and adapters for APIs, queues, and persistence. |
| 7 | [CQRS architecture](07-cqrs-architecture.md) | Separate command (write) and query (read) paths and data models. |

Browse any step for diagrams, pros and cons, technology picks, and real-world examples.
