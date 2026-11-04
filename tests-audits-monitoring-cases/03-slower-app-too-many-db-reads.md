# Case 03 — Slower every month: too many reads, not too few servers

**Type:** Database performance audit · **Stack:** PostgreSQL (similar on SQL Server / MySQL) · **Outcome:** Latency cut ~80% with query and index changes—no vertical scale

## Description

A B2B dashboard felt fine at launch; over **12–18 months** list and search endpoints crept from hundreds of milliseconds to **8–15 seconds**. Leadership assumed “we outgrew the server.” Measurement showed the database doing **orders of magnitude more logical reads per request** than the UI needed—the classic **queries with too many reads**—plus a few missing indexes. Scaling CPU/RAM would have raised cost without fixing the cause.

![If the app slows down, diagnose before adding resources](03-diagnose-before-scale-infographic.png)

## Context

The app served **multi-tenant operations**: filtered lists of orders, shipments, and audit events. Traffic grew steadily but not explosively; **row counts** in the main tables did (millions per tenant). The team had healthy connection pooling and no obvious outage—just **progressive slowness** on a handful of routes.

Infra metrics looked “busy but not red”: CPU sometimes spiked during peak, disk queue occasionally wavered. That pattern often triggers a **bigger instance** proposal. This audit started with the opposite question: **what does each slow request ask the database to read?**

## Symptom (what users and monitoring saw)

- Same features, **worse latency over time** (correlated with data volume, not traffic alone).
- p95 on `/api/orders/search` and `/api/shipments` rose from ~400 ms to **10+ s**.
- Database **IOPS and buffer cache hit rate** looked acceptable at the cluster level—aggregates hid per-query waste.
- No single “bad deploy”; behavior felt like **gradual rot**.

## Audit checklist (causes that are not “buy a bigger box”)

When an application takes longer and longer, the problem is **not always the server**. Common causes to rule in or out **before** scaling:

| Cause | What to look for | This case |
|-------|------------------|-----------|
| **Queries with too many reads** | High logical reads / buffers per execution; wide scans | **Primary root cause** |
| Locks between sessions | `pg_locks`, wait events, long transactions holding rows | Minor contributor during batch jobs |
| Inefficient execution plans | `EXPLAIN (ANALYZE, BUFFERS)`; nested loops on huge tables | Seq scans on `orders` after filters removed index use |
| Missing or wrong indexes | Predicates without supporting indexes; unused indexes | Composite index on `(tenant_id, status, created_at)` missing |
| CPU / memory / disk pressure | Saturation at idle; not explained by one query | Not the main story—symptoms followed read amplification |

**Lesson from the slide:** adding resources without measuring can **increase cost without resolving the cause**. **First, diagnose.**

## What “too many reads” looked like in practice

Three concrete patterns showed up in profiling (pg_stat_statements + `EXPLAIN ANALYZE`):

### 1. Search that scanned the tenant’s history

The ORM generated something equivalent to:

```sql
SELECT o.*, c.*, l.*
FROM orders o
LEFT JOIN customers c ON ...
LEFT JOIN order_lines l ON ...
WHERE o.tenant_id = $1
  AND o.status = ANY($2)
  AND o.created_at >= $3
ORDER BY o.created_at DESC
LIMIT 50;
```

With **no usable index** for `(tenant_id, status, created_at)`, PostgreSQL read **hundreds of thousands of heap pages** to return **50 rows**. Logical reads per request were in the **millions** under concurrent users.

### 2. “Helpful” `SELECT *` and eager loading

API handlers loaded full entity graphs for a table that displayed **six columns**. Every list request pulled wide rows and child collections, multiplying reads across joins.

### 3. Count query heavier than the page

Pagination ran a separate `COUNT(*)` with the **same weak plan** as the list—so each UI page paid for two full scans.

None of these fail loudly; they **scale badly with data**.

## Decision (diagnose, then smallest fix)

| Do first | Defer |
|----------|--------|
| Capture top queries by **total time** and **mean buffers** | Bigger instance |
| `EXPLAIN (ANALYZE, BUFFERS)` on slow routes | Read replicas (reads still wasteful) |
| Add **narrow indexes** matching filters + sort | Cache everything without fixing reads |
| Return **projections** (only columns the UI needs) | Blame “PostgreSQL doesn’t scale” |

## Changes that worked

1. **Composite index** aligned with the filter and sort: `(tenant_id, status, created_at DESC)`—list route dropped from ~12 s to **~400 ms** in staging with production-like volume.
2. **Explicit SELECT list** and lazy load for detail views only—cut logical reads on list endpoints by ~70%.
3. **Approximate or cached counts** for large result sets (and a capped “500+” label)—removed the double full scan on every page turn.
4. **Batch job window** adjusted so long-running reports did not hold locks during peak—secondary win on lock waits.

Same database instance class; same application servers.

## Result

- Search/list p95: **~10 s → ~1.2 s** (worst tenants improved most).
- Logical reads per list request: down **~85%** (measured in `EXPLAIN BUFFERS` and pg_stat_statements).
- **No** immediate hardware upgrade; cost avoided until real saturation appeared elsewhere.

## Lessons for tests, audits, and monitoring

1. **Trend latency with row count** — If slowness tracks table growth, suspect read amplification and plans, not only QPS.
2. **Monitor per-query reads**, not only CPU — buffers/read, rows read vs rows returned, seq scan time in logs or APM DB panels.
3. **Load tests with realistic volume** — Staging with 10k rows hides scans that hurt at 10M.
4. **Index reviews when predicates change** — A feature flag that adds a filter can silently defeat an old index.
5. **Scale last** — After diagnosis, scaling is a valid choice; before diagnosis, it is often an expensive guess.

## Discussion

When your app “needs a bigger database,” what evidence do you require—EXPLAIN plans, buffer counts, or a load test on a restored snapshot? Which of the five causes in the checklist do you see most often in production?

---

[← Case 02](02-fastapi-200-ok-silent-python-bugs.md) | [Cases index](index.md)
