# Step 4 — Assertions, validations and authentication

## What to validate in API tests?

| Area | What to check |
|------|----------------|
| Status code | Expected success or error code (200, 201, 400, 401, 404). |
| Response body | Field values, arrays, error codes in JSON. |
| Headers | `content-type`, auth challenges, caching directives. |
| Schema | Required keys, types, nested objects (manual or JSON Schema). |
| Response time | Elapsed ms under team SLA for critical endpoints. |

## Common assertions in Playwright

**Status code**

```typescript
const response = await request.get('/api/users');
expect(response.status()).toBe(200);
```

**Field in JSON body**

```typescript
const data = await response.json();
expect(data.name).toBe('John');
```

**Success range (2xx)**

```typescript
const response = await request.get('/api/users');
expect(response.ok()).toBeTruthy();
```

## Authentication types

| Type | Description |
|------|-------------|
| Bearer token | Token in `Authorization: Bearer <token>`. |
| Basic auth | Username and password encoded per RFC 7617. |
| API key | Key in header or query param, depending on service docs. |

## Real workflow with authentication

```mermaid
flowchart LR
  L[Login API] --> T[Capture token]
  T --> H[Set Authorization header]
  H --> A[Call secured API]
  A --> V[Validate response]
```

1. Call login with test credentials.
2. Read token from JSON body or header.
3. Build a context or per-request headers with the token.
4. Invoke protected endpoints.
5. Assert status, body, and error handling.

## Positive vs negative validation

| Positive scenarios | Negative scenarios |
|--------------------|--------------------|
| Valid token → 200 | Invalid token → 401 |
| Correct data in body | Missing `Authorization` → 401 |
| Expected fields present | Expired token → 401 |
| Schema matches contract | Wrong payload → 400 |
| Response within time budget | Error body contains code and message |

## Best practices

- Centralize login in an **auth helper**; do not copy paste tokens in every spec.
- Store base URLs, users, and payloads in **config or data files**, not hard-coded in assertions.
- Assert **meaningful fields** instead of entire huge JSON blobs.
- Prefer **stable test accounts** or factories over production data.
- Assert **error responses** with the same care as happy paths.
- Keep helpers small and composable for maintainability.

## Key note

Strong assertions make API suites reliable: each test should state clearly what “correct” means for status, data, and errors.

## Hands-on — Bearer helper and split tests

### Auth helper pattern

Create `src/helpers/auth.ts` (or inline in early labs):

```typescript
import { expect, type APIRequestContext } from 'PLAYWRIGHT_TEST';

export async function loginAndGetToken(
  request: APIRequestContext,
  baseURL: string,
): Promise<string> {
  const response = await request.post(`${baseURL}/auth/login`, {
    data: { username: process.env.API_USER, password: process.env.API_PASS },
  });
  expect(response.ok()).toBeTruthy();
  const body = await response.json();
  return body.accessToken as string;
}

export function bearerHeaders(token: string): Record<string, string> {
  return { Authorization: `Bearer ${token}` };
}
```

For local practice without a real auth server, mock the helper return in unit-style tests or point at a staging login you control.

### Positive and negative as separate tests

```typescript
import { test, expect } from 'PLAYWRIGHT_TEST';
import { bearerHeaders, loginAndGetToken } from '../src/helpers/auth';

const baseURL = process.env.API_BASE_URL ?? 'https://api.example.com';

test('secured profile returns 200 with valid token', async ({ request }) => {
  const token = await loginAndGetToken(request, baseURL);
  const response = await request.get(`${baseURL}/profile/me`, {
    headers: bearerHeaders(token),
  });
  expect(response.status()).toBe(200);
  const profile = await response.json();
  expect(profile.id).toBeTruthy();
});

test('secured profile returns 401 without token', async ({ request }) => {
  const response = await request.get(`${baseURL}/profile/me`);
  expect(response.status()).toBe(401);
});

test('secured profile returns 401 with invalid token', async ({ request }) => {
  const response = await request.get(`${baseURL}/profile/me`, {
    headers: bearerHeaders('not-a-real-token'),
  });
  expect(response.status()).toBe(401);
});
```

Use environment variables for secrets in CI; never commit live tokens.

---

[Index](index.md) | [← Prev](03-http-methods-in-playwright.md) | [Next →](05-real-world-playwright-api-framework.md)
