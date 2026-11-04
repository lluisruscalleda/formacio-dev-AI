# Step 9. Service Discovery

Lets services find each other by logical name instead of hard-coded IPs as instances scale up and down.

## Why it matters

- Operators and backend engineers encounter **service discovery** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Prefer DNS or a registry (Kubernetes Services, Consul, cloud LB) over static host lists.

## Tip

Health-aware discovery avoids routing to crashed instances.

---

[← Prev](08-kubernetes.md) | [Index](index.md) | [Next →](10-circuit-breakers.md)
