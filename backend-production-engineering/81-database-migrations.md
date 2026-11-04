# Step 81. Database Migrations

Versioned, repeatable scripts evolve schema and data alongside application releases.

## Why it matters

- Operators and backend engineers encounter **database migrations** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Make migrations **backward compatible** for rolling deploys (expand-contract pattern).

## Tip

Run migrations in CI against a copy of production-like data when possible.

---

[← Prev](80-ssrf.md) | [Index](index.md) | [Next →](82-schema-versioning.md)
