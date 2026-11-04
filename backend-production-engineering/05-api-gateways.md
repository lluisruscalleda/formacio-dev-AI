# Step 5. API Gateways

Single entry point for clients that handles routing, auth, throttling, request transformation, and sometimes aggregation.

## Why it matters

- Operators and backend engineers encounter **api gateways** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Put cross-cutting concerns (auth, rate limits, WAF rules) in the gateway—not duplicated in every service.

## Tip

Avoid turning the gateway into a second monolith; keep business logic in services.

---

[← Prev](04-reverse-proxies.md) | [Index](index.md) | [Next →](06-ci-cd.md)
