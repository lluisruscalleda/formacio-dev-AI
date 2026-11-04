# Step 5. Layered (N-tier) architecture

## What it is

Code is split into **horizontal layers**, each with a single responsibility. Requests flow **downward**: presentation (UI or controllers) → business logic → data access → database.

## Diagram

```mermaid
flowchart TB
  P["Presentation layer\n(UI / Controllers)"]
  B["Business layer\n(Services / domain rules)"]
  D["Data access layer\n(Repository / DAO)"]
  DB[(Database)]
  P --> B --> D --> DB
```

## When to use

- Classic enterprise or CRUD applications with clear separation of concerns.
- Teams want **testable business rules** without HTTP or SQL in the same class.
- Frameworks (Spring, .NET, Rails with service objects) already encourage layers.

## Pros and cons

| Pros | Cons |
|------|------|
| Familiar structure for many developers | Can become “lasagna” with pass-through layers |
| Business logic isolated from UI and SQL | Risk of anemic domain models in the business layer |
| Easier unit tests on services | Changes may touch many layers for one feature |
| Maps cleanly to 3-tier deployment | Not enough alone for microservice boundaries |

## Real-world example

A **Spring MVC** app: `@RestController` calls `OrderService`, which uses `OrderRepository` (JPA) to persist entities. Controllers never embed SQL; repositories never format JSON responses.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **Spring MVC** / **Spring WebFlux** | Presentation layer (controllers) separate from services. |
| **ASP.NET Core** (Controllers → Services → Repositories) | Built-in layered stack on .NET. |
| **JPA** / **Hibernate** / **Entity Framework** | Data access layer; SQL stays out of controllers. |
| **JUnit** / **xUnit** + mocks for services | Test business layer without HTTP or database. |
| **Clean Architecture** folder layout | Dependencies point inward (domain does not import web). |

## Key point

Keep **dependencies pointing inward** — upper layers depend on lower abstractions, not the reverse.

---

[Index](index.md) | [← Prev](04-serverless-architecture.md) | [Next →](06-hexagonal-architecture.md)
