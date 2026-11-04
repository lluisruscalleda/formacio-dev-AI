# Step 77. CSRF

Cross-Site Request Forgery tricks a logged-in browser into unwanted actions on your site.

## Why it matters

- Operators and backend engineers encounter **csrf** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Use SameSite cookies, CSRF tokens for cookie-auth forms, and re-auth for sensitive actions.

## Tip

JWT in Authorization header is less CSRF-prone than cookie-only auth for SPAs.

---

[← Prev](76-cors.md) | [Index](index.md) | [Next →](78-sql-injection.md)
