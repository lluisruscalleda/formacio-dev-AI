# Step 2. Microservices architecture

## What it is

The system is a **set of small services**, each owning a slice of business capability and usually its **own database**. Clients reach the system through an **API gateway** that routes to User, Order, Payment, and other services.

## Diagram

```mermaid
flowchart LR
  C[Client] --> GW[API Gateway]
  GW --> US[User Service]
  GW --> OS[Order Service]
  GW --> PS[Payment Service]
  US --> UDB[(User DB)]
  OS --> ODB[(Order DB)]
  PS --> PDB[(Payment DB)]
```

## When to use

- Different parts of the system need **independent scale, deploy, or tech stack**.
- Teams are organized around services with clear ownership.
- You can invest in **platform tooling**: CI/CD per service, service mesh, observability, contract tests.

## Pros and cons

| Pros | Cons |
|------|------|
| Scale and deploy services independently | Distributed failures and partial outages |
| Team autonomy per service | Network latency and versioning between services |
| Polyglot stacks where justified | Data consistency across services is hard (sagas, events) |
| Blast radius contained per service | Higher ops, security, and on-call surface |

## Real-world example

At **Netflix-scale** (conceptually), playback, billing, and recommendations evolve on different schedules. An API gateway fronts hundreds of services; each team owns APIs, storage, and SLOs. New engineers learn boundaries via API contracts, not one giant codebase.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **Kong** / **NGINX** / **AWS API Gateway** | Single entry point, routing, rate limits, and auth at the edge. |
| **Kubernetes** / **ECS** / **Nomad** | Independent deploy, scale, and rollbacks per service. |
| **gRPC** / **REST** + **OpenAPI** | Stable contracts between teams; versioned APIs. |
| **Istio** / **Linkerd** (service mesh) | mTLS, retries, and observability across many services. |
| **Prometheus** + **Grafana** / **OpenTelemetry** | Per-service SLOs and blast-radius debugging. |
| **Debezium** / **Temporal** (sagas) | Cross-service workflows and consistency patterns. |

## Key point

Microservices solve **organizational and scaling** problems; they are not a default for every backend.

---

[Index](index.md) | [← Prev](01-monolith-architecture.md) | [Next →](03-event-driven-architecture.md)
