# Step 61. Metrics

Numeric time-series (counters, gauges, histograms) for dashboards and alerting.

## Why it matters

- Operators and backend engineers encounter **metrics** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Use histograms for latency—not averages alone.

## Tip

Label cardinality explosion (unique user IDs as labels) breaks TSDBs.

---

[← Prev](60-distributed-tracing.md) | [Index](index.md) | [Next →](62-alerts.md)
