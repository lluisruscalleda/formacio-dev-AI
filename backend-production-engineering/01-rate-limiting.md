# Step 1. Rate Limiting

Controls how many requests a client or tenant may send in a time window so abusive or accidental traffic cannot overwhelm your service.

## Why it matters

- Operators and backend engineers encounter **rate limiting** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Example (Express + in-memory token bucket sketch)

```javascript
// Pseudocode: prefer Redis/API gateway in production
function allow(key, limit, windowMs) {
  const bucket = getBucket(key);
  refill(bucket, limit, windowMs);
  if (bucket.tokens >= 1) { bucket.tokens -= 1; return true; }
  return false;
}
```

## Diagram

```mermaid
flowchart LR
  Client --> GW[API Gateway / WAF]
  GW -->|429 if over quota| Client
  GW --> App[Application]
```

## Key point

Limit at the edge (gateway or CDN) and again on hot paths; return **429** with **Retry-After** when possible.

## Tip

Use token bucket or sliding window for burst-friendly APIs; separate limits for auth vs anonymous traffic.

---

[Index](index.md) | [Next →](02-caching.md)
