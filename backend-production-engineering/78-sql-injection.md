# Step 78. SQL Injection

Untrusted input concatenated into SQL lets attackers read or mutate database data.

## Why it matters

- Operators and backend engineers encounter **sql injection** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```python
# Bad: f-string SQL
# Good:
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

## Key point

Always use parameterized queries / prepared statements.

## Tip

ORMs help but raw SQL strings still need parameters.

---

[← Prev](77-csrf.md) | [Index](index.md) | [Next →](79-xss.md)
