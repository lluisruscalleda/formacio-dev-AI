# Case 02 — 200 OK but broken: silent Python mistakes in FastAPI

**Type:** Code audit / static analysis · **Stack:** FastAPI, SQLAlchemy, PostgreSQL · **Outcome:** Green HTTP status with wrong behavior—no exceptions

## Description

While building a FastAPI API with SQLAlchemy and PostgreSQL, endpoints often returned **200 OK** even when persistence, branching, or error responses never ran. The failures were **silent**: valid Python that skips work because a function was referenced instead of called, or a response was built without `return`.

![Silent failures: references vs execution, strict linter, FastAPI](02-python-fastapi-silent-failures-infographic.png)

## Context

FastAPI happily serializes whatever the route handler **returns**. If the handler falls off the end without hitting a `return`, the client may get **`null` with 200**. SQLAlchemy sessions do not commit or close themselves when you write `db.commit` instead of `db.commit()`—again, no error, just missing side effects.

This case is about **monitoring and review** when something “fails without failing”: tests that only assert status code, or manual checks that say “no stack trace.”

## Symptom (what looked healthy)

- HTTP **200 OK** on routes that “should” 404 or persist data.
- **No exceptions** in logs; CI green if it only checks status codes.
- Subtle data bugs: missing rows, pool exhaustion, identical timestamps on every insert.

## Five patterns that were easy to miss

| # | Mistake | What Python does | What you observe |
|---|---------|------------------|------------------|
| 1 | `db.commit` | References the method; never runs it | Transactions never committed; data “saved” in the request but gone after |
| 2 | `db.close` | Same | Connections stay open; pool exhaustion under load |
| 3 | `.first` (no `()`) | Reference to bound method, always truthy | `if not data` never triggers; wrong branch |
| 4 | `JSONResponse(404)` without `return` | Builds a response object and discards it | **200** with `null` body instead of 404 |
| 5 | `default=datetime.now()` | Calls `now()` **once** at definition time | Every row shares the same timestamp |

### The core pattern (parentheses)

```python
# Before — reference only (valid syntax, no call)
db.commit

# After — execution
db.commit()
```

Writing a callable name without `()` is syntactically valid. Python does not warn you; the line simply does not perform the side effect.

### Missing `return` on error paths

```python
# Before — FastAPI never sees this response
if not item:
    JSONResponse(status_code=404, content={"detail": "Not found"})

# After
if not item:
    return JSONResponse(status_code=404, content={"detail": "Not found"})
```

### Callable default vs evaluated default

```python
# Before — one timestamp frozen at import/ class body time
created_at: datetime = Field(default=datetime.now())

# After — pass the callable; ORM/Pydantic invokes it per instance
created_at: datetime = Field(default=datetime.now)
# or default_factory=datetime.now for dataclasses / some validators
```

(Exact API depends on Pydantic v1/v2; the audit question is always: **is this evaluated once or on each new record?**)

## What fixed the class of bugs

1. **Code review habit** — When behavior is “impossible,” scan for missing `()` and missing `return` on non-happy paths first.
2. **Strict static analysis** — Tools such as **Ruff**, **Pylint**, and **Mypy** (with sensible rules) catch many “statement with no effect” and unreachable-response patterns before merge.
3. **Tests beyond 200** — Assert response body, DB state after commit, connection metrics, and status codes on error routes—not only “no 500.”
4. **CI** — Run linters and integration tests on every PR (same infographic footer: document practices + pipeline gates).

## Lessons for tests, audits, and monitoring

1. **200 + null is a smell** — The handler finished without returning the object you thought you built.
2. **“Fails without failing”** — Prioritize parentheses and returns before chasing infra or “maybe Postgres.”
3. **ORM sessions** — Audit teardown paths (`commit`/`rollback`/`close`) in middleware and dependencies; load tests expose leaked connections.
4. **Alerts** — Pool saturation, rising open connections, and API tests that assert `{ "detail": "Not found" }` on 404 routes catch regressions early.

## Discussion

Which checks do you enforce in CI for FastAPI (or Flask/Django) projects—Ruff rules, custom AST checks, contract tests? Where do you still rely on human review for `return` on every branch?

---

[← Case 01](01-same-page-ef-analytics-to-dapper.md) | [Case 03 →](03-slower-app-too-many-db-reads.md) | [Cases index](index.md)
