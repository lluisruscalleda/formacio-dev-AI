# Step 13. Exponential Backoff

Increases delay between retries exponentially (often with jitter) so recovering systems are not hammered.

## Why it matters

- Operators and backend engineers encounter **exponential backoff** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Full jitter (`sleep = random(0, min(cap, base * 2**attempt))`) reduces thundering herds.

## Tip

Retry budgets at the client and max concurrency limits at the server work together.

---

[← Prev](12-retries.md) | [Index](index.md) | [Next →](14-idempotency.md)
