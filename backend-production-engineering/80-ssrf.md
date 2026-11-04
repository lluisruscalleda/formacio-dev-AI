# Step 80. SSRF

Server-Side Request Forgery makes your server fetch attacker-chosen URLs (metadata, internal IPs).

## Why it matters

- Operators and backend engineers encounter **ssrf** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Block link-local and private IP ranges; validate URLs against allowlists.

## Tip

Disable unnecessary URL fetch features in webhooks and importers.

---

[← Prev](79-xss.md) | [Index](index.md) | [Next →](81-database-migrations.md)
