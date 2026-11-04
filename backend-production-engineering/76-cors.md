# Step 76. CORS

Cross-Origin Resource Sharing controls which browser origins may call your API with credentials.

## Why it matters

- Operators and backend engineers encounter **cors** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Never use `Access-Control-Allow-Origin: *` with credentials.

## Tip

Preflight OPTIONS must be handled consistently on all routes.

---

[← Prev](75-ddos-protection.md) | [Index](index.md) | [Next →](77-csrf.md)
