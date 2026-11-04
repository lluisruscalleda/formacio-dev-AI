# Step 107. Build Caching

Reuses prior compile layers, dependency downloads, and test artifacts to shorten CI time.

## Why it matters

- Operators and backend engineers encounter **build caching** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Cache keyed by lockfiles (`package-lock.json`, `go.sum`).

## Tip

Invalidate cache when toolchain version changes.

---

[← Prev](106-helm-charts.md) | [Index](index.md) | [Next →](108-dependency-hell.md)
