# Step 89. Cold Starts

Latency spike when a serverless function or scaled-to-zero instance boots before handling traffic.

## Why it matters

- Operators and backend engineers encounter **cold starts** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Keep dependencies minimal; use provisioned concurrency for hot paths.

## Tip

Warmup traffic or smaller deployment packages reduce init time.

---

[← Prev](88-cost-optimization.md) | [Index](index.md) | [Next →](90-serverless-limits.md)
