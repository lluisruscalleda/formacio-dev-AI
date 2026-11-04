# Step 52. Blue-Green Deployment

Two identical environments: traffic switches from old (blue) to new (green) in one cutover.

## Why it matters

- Operators and backend engineers encounter **blue-green deployment** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Instant rollback by switching traffic back to blue.

## Tip

Migrate DB changes compatibly so both colors can run during transition.

---

[← Prev](51-feature-flags.md) | [Index](index.md) | [Next →](53-canary-releases.md)
