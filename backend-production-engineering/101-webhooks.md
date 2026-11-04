# Step 101. Webhooks

HTTP callbacks notify external systems when events occur—inverse of polling.

## Why it matters

- Operators and backend engineers encounter **webhooks** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Sign payloads (HMAC), verify timestamps, and retry with backoff on receiver failures.

## Tip

Expose idempotent receiver endpoints keyed by event ID.

---

[← Prev](100-grpc.md) | [Index](index.md) | [Next →](102-api-versioning.md)
