# Step 1. Monolith architecture

## What it is

All application capabilities — user accounts, orders, payments, and related logic — live in **one codebase** and **one deployable unit**. Modules may be organized in folders or packages, but they typically share a **single database** and process.

## Diagram

```mermaid
flowchart LR
  C[Client] --> APP["Application\nUser Module | Order Module | Payment Module"]
  APP --> DB[(Database)]
```

## When to use

- Early product or MVP when speed of change matters more than independent scaling.
- Small team that benefits from one repo, one build, and simple debugging.
- Domain is still unstable — splitting services too early creates wrong boundaries.

## Pros and cons

| Pros | Cons |
|------|------|
| Simple deploy and local dev | Entire app scales as one unit |
| Easy refactors across modules | One bug can affect whole system |
| One transaction boundary for strong consistency | Long build/test cycles as code grows |
| Lower operational overhead | Harder to adopt different tech per area later |

## Real-world example

A team ships a **simple e-commerce MVP**: one Spring or Django app with user registration, cart, and Stripe checkout in one repository, one PostgreSQL instance, one Docker image to production. They revisit microservices only when checkout or catalog need independent scale or release cadence.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **Spring Boot** / **Django** / **Rails** | One deployable app with clear modules (packages, apps, engines) inside a modular monolith. |
| **PostgreSQL** / **MySQL** | Single database for strong consistency and simple transactions across modules. |
| **Docker** + **Docker Compose** | One image or compose stack for local dev and production parity. |
| **Gradle** / **Maven** / **Poetry** | One build pipeline; refactor across modules without cross-repo releases. |
| **Modulith** (Spring) / package-by-feature | Enforce boundaries inside the monolith before splitting services. |

## Key point

Start with a **well-modular monolith** (clear packages, bounded contexts inside the repo) before splitting into distributed services.

---

[Index](index.md) | [Next →](02-microservices-architecture.md)
