# Step 60. Distributed Tracing

Follows one request across services with span IDs—shows where latency and errors originate.

## Why it matters

- Operators and backend engineers encounter **distributed tracing** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Propagate trace context (W3C `traceparent`) on every outbound call.

## Tip

Sample in production (e.g. 1–10%) but keep error traces.

---

[← Prev](59-logging.md) | [Index](index.md) | [Next →](61-metrics.md)
