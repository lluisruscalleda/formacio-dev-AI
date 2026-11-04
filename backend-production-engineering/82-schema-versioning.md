# Step 82. Schema Versioning

Tracks compatible evolution of event and API payloads so producers and consumers can roll independently.

## Why it matters

- Operators and backend engineers encounter **schema versioning** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Add fields as optional; avoid breaking renames without dual-write periods.

## Tip

Use schema registry for Avro/Protobuf in Kafka pipelines.

---

[← Prev](81-database-migrations.md) | [Index](index.md) | [Next →](83-disaster-recovery.md)
