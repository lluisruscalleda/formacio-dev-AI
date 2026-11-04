# Step 54. Rolling Deployments

Replaces instances gradually so the service stays up during deploy—default in Kubernetes.

## Why it matters

- Operators and backend engineers encounter **rolling deployments** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Set `maxUnavailable` and `maxSurge` to control blast radius.

## Tip

Ensure backward-compatible APIs during rollouts.

---

[← Prev](53-canary-releases.md) | [Index](index.md) | [Next →](55-rollbacks.md)
