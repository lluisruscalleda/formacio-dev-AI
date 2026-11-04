# Step 3. Load Balancing

Distributes incoming requests across multiple healthy backend instances so no single server bears all traffic.

## Why it matters

- Operators and backend engineers encounter **load balancing** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```mermaid
flowchart TB
  LB[Load balancer]
  LB --> A[App 1]
  LB --> B[App 2]
  LB --> C[App 3]
```

## Key point

Combine health checks with **session affinity only when required** (sticky sessions complicate deploys).

## Tip

Round-robin is fine for homogeneous workers; use least-connections when request duration varies widely.

---

[← Prev](02-caching.md) | [Index](index.md) | [Next →](04-reverse-proxies.md)
