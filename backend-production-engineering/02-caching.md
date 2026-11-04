# Step 2. Caching

Stores frequently read data closer to the consumer (in-process, Redis, or CDN) to cut latency and database load.

## Why it matters

- Operators and backend engineers encounter **caching** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Patterns

| Pattern | Use when |
|---------|----------|
| Cache-aside | App manages cache explicitly |
| Read-through | Cache library loads on miss |
| Write-through | Writes go to cache and backing store together |

```python
def get_user(user_id):
    hit = redis.get(f"user:{user_id}")
    if hit:
        return json.loads(hit)
    user = db.fetch_user(user_id)
    redis.setex(f"user:{user_id}", 300, json.dumps(user))
    return user
```

## Key point

Cache **read-heavy, relatively stable** data; always define TTL and invalidation before you cache.

## Tip

Cache-aside is the default pattern: read cache → on miss load DB → populate cache.

---

[← Prev](01-rate-limiting.md) | [Index](index.md) | [Next →](03-load-balancing.md)
