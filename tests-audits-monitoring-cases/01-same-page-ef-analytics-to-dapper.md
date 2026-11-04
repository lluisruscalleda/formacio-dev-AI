# Case 01 — Same page, same DB: 45s analytics with EF → 2s with Dapper

**Type:** Performance audit · **Domain:** .NET booking platform (houses & apartments) · **Outcome:** ~45s → ~2s page load, zero infra change

## Description

An analytics screen stayed on Entity Framework like the rest of the app until filters and large result sets made EF spend tens of seconds building and running the query. The fix was not more servers—it was scoping raw SQL (Dapper) to that one hot path while CRUD stayed on EF.

![Before/after: EF ~45s vs Dapper + SQL ~2s](01-ef-vs-dapper-analytics-infographic.png)

## Context

The product was a **booking platform** for houses and apartments. Day-to-day screens—create booking, update property, payments—used **Entity Framework** and that was appropriate: clear models, migrations, and safe CRUD.

**Analytics** was different: many optional filters, joins across bookings/properties/payments, grouping and aggregates over **large historical sets**. The UI and database did not change; only the way one report was loaded did.

## Symptom (what users and monitoring saw)

- One **analytics page** took on the order of **~45 seconds** to become usable.
- Same deployment, same database, same server—so the first instinct (“scale out”) did not match the evidence.
- Other EF-backed pages remained fast enough; the pain was **localized** to heavy read/analytics.

Treat this as a **performance audit** trigger: tail latency on a specific route, not cluster-wide CPU saturation.

## What EF was doing (before)

The report roughly followed familiar LINQ:

```csharp
var report = await db.Bookings
    .Include(b => b.Property)
    .Include(b => b.Payments)
    .Where(/* many filters */)
    .GroupBy(/* ... */)
    .ToListAsync();
```

That pattern is fine for small graphs of entities. On analytics it often implies:

- **Wide includes** materializing more rows and columns than the grid needs.
- **SQL shape** chosen by the ORM (nested selects, client-side grouping, or plans that do not match how you would hand-tune for filters + `GROUP BY`).
- **Large intermediate results** crossing the app/database boundary before aggregation.

Forty-five seconds is a sign the **query plan and projection**, not hardware, were the bottleneck.

## Decision (where to draw the line)

| Keep on EF | Move to Dapper + SQL |
|------------|----------------------|
| CRUD, transactions, domain rules | This analytics report only |
| Screens where EF SQL is good enough | Large filtered aggregates with explicit joins and `GROUP BY` |
| Teams that benefit from change-tracked entities | Read-only projections (`ReportRow`) with no tracking |

**Principle:** an ORM is a **great default, not a rule**. Change **only** the part where the default stops working.

## Change (after)

The heavy path became **one hand-written query** executed with Dapper:

```csharp
var report = await conn.QueryAsync<ReportRow>(
    @"SELECT ... FROM Bookings b
      JOIN Properties p ON ...
      WHERE ... GROUP BY ...",
    filters);
```

Same connection string, same authorization rules, same UI—only the **read model** for analytics was optimized: correct joins, selective columns, filters pushed to SQL, aggregation in the database.

## Result

- Page load: **~45s → ~2s** (same page, database, server).
- **No** parallel rewrite of the whole codebase; EF remained for everything else.
- Risk surface stayed bounded: parameterized SQL, reviewed plan, tests on filter combinations that mattered.

## Lessons for tests, audits, and monitoring

1. **Reproduce with scope** — Time the specific endpoint or query, capture EF-generated SQL or `EXPLAIN`, compare row counts returned vs rows needed for the UI.
2. **Do not default to scale-first** — If one route is slow and others are fine, audit query shape before adding replicas.
3. **Hybrid persistence is normal** — EF + Dapper in one app is a common, maintainable split when boundaries are documented (which endpoints use raw SQL and why).
4. **Monitor the fix** — Track p95/p99 for that route, error rate, and database time; alert on regression after filter or schema changes.
5. **Document the line** — Future contributors need to know analytics is intentionally off-ORM so they do not “helpfully” port it back to LINQ without measuring.

## Discussion

Where do you draw the line between EF (or your ORM) and raw SQL in your projects? Common answers:

- Raw SQL when **EXPLAIN** shows bad plans EF cannot fix without fighting the mapper.
- Stay on EF when **writes, relationships, and migrations** dominate and reads are small.
- Micro-ORM (Dapper) when you want **thin mapping** without giving up parameters and typed rows.

---

[← Cases index](index.md)
