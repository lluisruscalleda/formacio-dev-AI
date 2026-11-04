# Step 12. Retries

Re-attempts failed operations when failures may be transient (network blip, 503 from overloaded peer).

## Why it matters

- Operators and backend engineers encounter **retries** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Retry only **idempotent** operations or when you have deduplication keys.

## Tip

Cap retry count; combine with jittered backoff (see step 13).

---

[← Prev](11-timeouts.md) | [Index](index.md) | [Next →](13-exponential-backoff.md)
