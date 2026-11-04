# Step 102. API Versioning

Strategy for evolving public APIs without breaking existing clients (URL, header, or content negotiation).

## Why it matters

- Operators and backend engineers encounter **api versioning** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Prefer additive changes; deprecate with timelines and metrics on old versions.

## Tip

Version at the resource contract level, not every field rename.

---

[← Prev](101-webhooks.md) | [Index](index.md) | [Next →](103-semantic-versioning.md)
