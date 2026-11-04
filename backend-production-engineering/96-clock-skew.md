# Step 96. Clock Skew

Different machines disagree on time—breaks ordering, TTL, and lease logic if ignored.

## Why it matters

- Operators and backend engineers encounter **clock skew** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Use NTP/chrony; prefer logical clocks (Lamport, vector) for ordering events.

## Tip

Do not use wall clock alone for distributed uniqueness.

---

[← Prev](95-network-partitions.md) | [Index](index.md) | [Next →](97-dns.md)
