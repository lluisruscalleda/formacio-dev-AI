# Step 25. Database Indexing

Data structures (B-tree, hash, GIN, etc.) that speed up lookups at the cost of write overhead and storage.

## Why it matters

- Operators and backend engineers encounter **database indexing** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```sql
CREATE INDEX idx_orders_user_created ON orders (user_id, created_at DESC);
EXPLAIN ANALYZE SELECT * FROM orders WHERE user_id = 42 ORDER BY created_at DESC LIMIT 20;
```

## Key point

Index columns used in **WHERE, JOIN, ORDER BY**—verify with `EXPLAIN`.

## Tip

Too many indexes slow writes; composite index column order matters.

---

[← Prev](24-server-sent-events.md) | [Index](index.md) | [Next →](26-query-optimization.md)
