# Step 14. Idempotency

Repeating the same request produces the same result—critical for safe retries and duplicate delivery from queues.

## Why it matters

- Operators and backend engineers encounter **idempotency** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```http
POST /payments HTTP/1.1
Idempotency-Key: 7b3e8c1a-2f4d-4e9a-b1c0-123456789abc
```

## Key point

Use **idempotency keys** (header or message ID) stored until the operation completes.

## Tip

PUT and DELETE are idempotent by HTTP semantics; POST usually needs an explicit key.

---

[← Prev](13-exponential-backoff.md) | [Index](index.md) | [Next →](15-message-queues.md)
