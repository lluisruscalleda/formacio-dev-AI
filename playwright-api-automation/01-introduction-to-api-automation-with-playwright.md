# Step 1 — Introduction to API automation with Playwright

## What is API automation?

API automation validates backend services by sending HTTP requests and checking responses automatically. Instead of clicking through a UI, tests call endpoints directly to confirm behavior, data, and contracts.

**Purpose:** verify that APIs work as expected, return correct data, and follow defined rules—without repeating manual Postman runs in every regression cycle.

## Why use Playwright for API testing?

| Benefit | Detail |
|---------|--------|
| Speed | Lightweight HTTP client; no browser launch required for pure API suites. |
| Built-in requests | `APIRequestContext` ships with the Playwright Test runner; no separate REST client dependency for most teams. |
| Assertions | `expect` integrates with response status, JSON parsing, and soft checks. |
| One stack | Same runner, reports, and CI wiring for API and UI end-to-end flows. |
| E2E glue | Seed data via API, then assert UI—or tear down after UI tests. |

## API testing vs UI testing

| Aspect | API testing | UI testing |
|--------|-------------|-------------|
| Speed | Faster | Slower (render, locators, animations) |
| Stability | More stable | Can be flaky when layout or timing changes |
| Layer tested | Backend services | Frontend and user journeys |
| Typical use | Business logic, data, contracts | UX, accessibility, visual flows |

## Key benefits for QA and SDET roles

- **Early bug detection** before UI is complete.
- **Backend validation** independent of CSS or component libraries.
- **Data setup**—create, update, and delete fixtures through APIs.
- **Faster regression** compared to full UI suites alone.
- **Higher reliability** when UI selectors churn but contracts stay stable.

## Where API automation fits in real projects

- **Service validation**—health checks and CRUD on core resources.
- **Microservices**—each service boundary gets focused contract tests.
- **Contract checks** between producer and consumer teams.
- **Pre-UI validation**—block releases when APIs fail even if mocks hide issues in the front end.
- **CI/CD**—gate merges on API smoke and regression jobs parallel to UI jobs.

## Basic flow of API automation

```mermaid
flowchart LR
  R[Request] --> S[API server]
  S --> P[Response]
  P --> V[Validation]
```

1. **Request** — choose method, URL, headers, and body (GET, POST, etc.).
2. **API server** — processes the call and returns status, headers, and payload.
3. **Response** — capture status code, headers, and body in the test.
4. **Validation** — assert status, fields, schema shape, and business rules.

## Key takeaway

API automation is a core skill for modern QA and SDET work. Playwright lets you grow from single-endpoint checks into shared helpers and pipeline-ready suites.

## Hands-on (optional mini lab)

Set up a tiny project and run one smoke GET against JSONPlaceholder.

1. Create a folder and initialize npm:

```bash
mkdir playwright-api-lab && cd playwright-api-lab
npm init -y
npm install -D PLAYWRIGHT_TEST
npx playwright install
```

2. Install the Playwright Test dev dependency from npm (registry: **playwright** scope, **test** package), then add `tests/smoke-get.spec.ts`. In snippets below, replace `PLAYWRIGHT_TEST` with that package’s module path before running.

```typescript
import { test, expect } from 'PLAYWRIGHT_TEST';

test('smoke: GET posts collection', async ({ request }) => {
  const response = await request.get(
    'https://jsonplaceholder.typicode.com/posts/1',
  );
  expect(response.status()).toBe(200);
  const body = await response.json();
  expect(body.id).toBe(1);
});
```

3. Run:

```bash
npx playwright test tests/smoke-get.spec.ts
```

You should see one passing test and a JSON body with `userId`, `id`, `title`, and `body`.

---

[Index](index.md) | [Next →](02-playwright-api-basics.md)
