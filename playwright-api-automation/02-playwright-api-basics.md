# Step 2 — Playwright API basics

## What is APIRequestContext?

`APIRequestContext` is Playwright’s HTTP client for sending requests **without** opening a browser window. Tests obtain it from the built-in `request` fixture or by calling `request.newContext()` with a base URL, default headers, and storage options.

Use it to:

- Hit REST endpoints directly in Playwright Test specs.
- Attach auth headers or cookies once per context.
- Share configuration across multiple calls, then dispose the context when done.

## Common request parts

| Part | Description |
|------|-------------|
| Base URL | Root of the API (for example `https://jsonplaceholder.typicode.com`). |
| Endpoint | Path to the resource (for example `/users/1`). |
| Headers | Metadata: `Content-Type`, `Authorization`, correlation IDs. |
| Query params | Filters and pagination in the URL (`?page=1&limit=10`). |
| Body | JSON or form data for POST, PUT, PATCH. |

## Basic API testing steps

```mermaid
flowchart LR
  C[Create context] --> Q[Send request]
  Q --> R[Capture response]
  R --> A[Validate]
  A --> X[Cleanup]
```

1. **Create request context** — set `baseURL`, default headers, timeout if needed.
2. **Send request** — GET, POST, PUT, PATCH, DELETE.
3. **Capture response** — status, headers, body text or JSON.
4. **Validate** — status code, fields, headers, optional timing.
5. **Cleanup** — delete created records or call `apiContext.dispose()`.

## Simple GET example

```typescript
import { test, expect } from 'PLAYWRIGHT_TEST';

test('get user details', async ({ request }) => {
  const apiContext = await request.newContext({
    baseURL: 'https://jsonplaceholder.typicode.com',
  });

  const response = await apiContext.get('/users/1');

  expect(response.status()).toBe(200);

  const data = await response.json();
  expect(data.id).toBe(1);
  expect(data.name).toBeTruthy();

  await apiContext.dispose();
});
```

## What to validate in the response?

- **Status code** — 200, 201, 400, 404, 500 as appropriate.
- **Response body** — JSON fields, arrays, error messages.
- **Key fields** — identifiers, names, flags your feature depends on.
- **Headers** — `content-type`, caching, rate-limit headers when relevant.
- **Response time** — optional SLA checks with `Date.now()` before and after the call.

## Common use cases

| Use case | Typical check |
|----------|----------------|
| Health check | GET `/health` returns 200 and `"status": "ok"`. |
| User details | GET `/users/{id}` returns stable id and profile fields. |
| Search | GET with query params returns filtered list length. |
| Config | GET `/config` returns feature flags for test toggles. |

## Mini flow

**Context** → **Request** → **Response** → **Assertions**

## Hands-on

### Expanded GET with the fixture

When you do not need a custom context, the test `request` fixture is enough:

```typescript
import { test, expect } from 'PLAYWRIGHT_TEST';

test('GET user via fixture', async ({ request }) => {
  const response = await request.get(
    'https://jsonplaceholder.typicode.com/users/1',
  );
  expect(response.ok()).toBeTruthy();
  const user = await response.json();
  expect(user.username).toBe('Bret');
});
```

### Always dispose custom contexts

If you call `request.newContext()`, dispose it in the same test (or `test.afterEach`) so connections do not leak in large suites:

```typescript
test('custom context lifecycle', async ({ request }) => {
  const ctx = await request.newContext({
    baseURL: 'https://jsonplaceholder.typicode.com',
  });
  try {
    const response = await ctx.get('/users/1');
    expect(response.status()).toBe(200);
  } finally {
    await ctx.dispose();
  }
});
```

### Query parameters

```typescript
test('GET posts with query params', async ({ request }) => {
  const response = await request.get(
    'https://jsonplaceholder.typicode.com/posts',
    { params: { userId: '1' } },
  );
  expect(response.status()).toBe(200);
  const posts = await response.json();
  expect(posts.length).toBeGreaterThan(0);
  for (const post of posts) {
    expect(post.userId).toBe(1);
  }
});
```

---

[Index](index.md) | [← Prev](01-introduction-to-api-automation-with-playwright.md) | [Next →](03-http-methods-in-playwright.md)
