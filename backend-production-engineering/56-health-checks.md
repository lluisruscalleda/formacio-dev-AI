# Step 56. Health Checks

Endpoints or scripts that report whether an instance should receive traffic.

## Why it matters

- Operators and backend engineers encounter **health checks** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Separate **liveness** (restart if broken) from **readiness** (member of load balancer pool).

## Tip

Health checks should be cheap and avoid hitting dependencies that are optional.

---

[← Prev](55-rollbacks.md) | [Index](index.md) | [Next →](57-liveness-and-readiness-probes.md)
