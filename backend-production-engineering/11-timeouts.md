# Step 11. Timeouts

Upper bound on how long a caller waits for an operation; prevents hung requests from tying up resources indefinitely.

## Why it matters

- Operators and backend engineers encounter **timeouts** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Set timeouts **end-to-end** from client through each hop; the slowest unset hop wins.

## Tip

Deadline propagation (gRPC metadata, `context.WithDeadline`) keeps nested calls aligned.

---

[← Prev](10-circuit-breakers.md) | [Index](index.md) | [Next →](12-retries.md)
