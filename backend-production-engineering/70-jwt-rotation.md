# Step 70. JWT Rotation

Signing keys for JSON Web Tokens are rotated on a schedule; old keys verify until tokens expire.

## Why it matters

- Operators and backend engineers encounter **jwt rotation** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Publish JWKS endpoint; support `kid` header for key selection.

## Tip

Short access token TTL + refresh tokens reduce stolen-token impact.

---

[← Prev](69-oauth.md) | [Index](index.md) | [Next →](71-tls.md)
