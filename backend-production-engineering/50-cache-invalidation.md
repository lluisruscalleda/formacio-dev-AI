# Step 50. Cache Invalidation

Removing or updating stale cached entries when underlying data changes—famously hard to get right.

## Why it matters

- Operators and backend engineers encounter **cache invalidation** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Prefer TTL + event-driven purge over infinite-lived keys.

## Tip

Surrogate-key purging lets you invalidate all pages for a product in one call.

---

[← Prev](49-edge-caching.md) | [Index](index.md) | [Next →](51-feature-flags.md)
