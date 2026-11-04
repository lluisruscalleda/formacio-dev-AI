# Step 49. Edge Caching

Stores responses at PoPs near users—subset of CDN strategy for HTML fragments and API GETs.

## Why it matters

- Operators and backend engineers encounter **edge caching** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Respect `Cache-Control` and surrogate keys for purge.

## Tip

Do not cache personalized responses without `Vary` or private cache directives.

---

[← Prev](48-cdn.md) | [Index](index.md) | [Next →](50-cache-invalidation.md)
