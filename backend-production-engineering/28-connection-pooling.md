# Step 28. Connection Pooling

Reuses a bounded set of DB connections instead of opening a new TCP session per request.

## Why it matters

- Operators and backend engineers encounter **connection pooling** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Pool size should match DB capacity—too many app instances × large pools exhaust `max_connections`.

## Tip

Set connection max lifetime below DB/network idle timeouts.

---

[← Prev](27-n-plus-one-queries.md) | [Index](index.md) | [Next →](29-read-replicas.md)
