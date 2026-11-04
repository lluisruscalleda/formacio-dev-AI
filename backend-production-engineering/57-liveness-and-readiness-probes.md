# Step 57. Liveness & Readiness Probes

Kubernetes probes: liveness restarts the pod; readiness removes it from Service endpoints until ready.

## Why it matters

- Operators and backend engineers encounter **liveness & readiness probes** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```yaml
readinessProbe:
  httpGet:
    path: /ready
    port: 8080
  periodSeconds: 5
livenessProbe:
  httpGet:
    path: /live
    port: 8080
  periodSeconds: 10
```

## Key point

Do not point liveness at downstream DB failure— that restarts all pods uselessly.

## Tip

Readiness can wait for migrations or warmup caches on startup.

---

[← Prev](56-health-checks.md) | [Index](index.md) | [Next →](58-monitoring.md)
