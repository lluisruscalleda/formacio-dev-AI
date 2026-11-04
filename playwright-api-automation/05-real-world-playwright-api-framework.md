# Step 5 — Real-world Playwright API framework

## Why a framework is needed

| Goal | Outcome |
|------|---------|
| Reusability | Write HTTP helpers once; reuse across dozens of specs. |
| Scalability | Add endpoints and suites without copy-paste. |
| Maintainability | Fix base URL or auth in one config layer. |
| Clean structure | New teammates know where data, helpers, and tests live. |

## Important framework parts

| Component | Description |
|-----------|-------------|
| Config | Environment, base URL, timeouts, retries. |
| Test data | Payloads, fixtures, JSON data files. |
| Utils | Shared utilities (dates, random data, file readers). |
| API helpers | Thin wrappers for GET, POST, PUT, PATCH, DELETE. |
| Auth helpers | Login, tokens, API keys, session refresh. |
| Assertions | Shared validators for status, schema snippets, error shape. |
| Test specs | Playwright tests that call helpers and assert outcomes. |
| Reporting | HTML report, logs, CI artifacts. |

## Suggested folder structure

```text
project-root/
├── src/
│   ├── api/        # API helpers and endpoint paths
│   ├── utils/      # Common utilities
│   ├── data/       # Test data (payloads, json)
│   └── config/     # Environment configs
├── tests/          # Test specifications
├── reports/        # Test reports (html, logs)
├── package.json
└── playwright.config.ts
```

## Real project flow

```mermaid
flowchart LR
  CFG[Read config] --> BLD[Build request]
  BLD --> SEND[Send API request]
  SEND --> VAL[Validate response]
  VAL --> LOG[Log and report]
  LOG --> CLN[Cleanup]
```

1. **Read config** — load env-specific base URL and credentials.
2. **Build request** — method, path, headers, body from helpers.
3. **Send API request** — through Playwright `request`.
4. **Validate response** — status, body, schema rules.
5. **Log / report** — Playwright HTML report and optional custom logs.
6. **Cleanup** — delete data or dispose contexts.

## Good framework practices

- Reusable methods for each domain (users, orders, billing).
- Keep **test data separate** from spec files.
- **Environment-based config** (dev, QA, staging)—never hard-code production URLs in tests.
- **Naming** — `users.api.ts`, `create-user.spec.ts`, not vague `test1.ts`.
- **Reporting** — fail fast in CI; archive HTML report as a build artifact.
- **Independent tests** — no order dependency; each test prepares its own data when possible.

## Where this helps in interviews

- Explain **why** you split config, helpers, and specs.
- Describe how the suite **scales** when new microservices appear.
- Walk through **debugging** a failing API test (status, trace, payload diff).
- Highlight **maintainability**: one place to update auth when the login contract changes.
- Narrate **end-to-end flow** from config load through cleanup.

## Final takeaway

Playwright API automation plus a clear folder layout shows you can ship regression suites that teams trust—not one-off scripts.

## Hands-on — scaffold the framework (course steps)

Follow these five phases to mirror the structure above in your repo.

### 1. Plan

- List APIs under test (resources, auth type, environments).
- Decide naming for helpers (`src/api/users.ts`) and specs (`tests/users/`).
- Pick CI command: `npx playwright test --project=api`.

### 2. Scaffold

```bash
mkdir -p src/{api,utils,data,config} tests reports
npm init -y
npm install -D PLAYWRIGHT_TEST
npx playwright install
```

Add scripts to `package.json`:

```json
{
  "scripts": {
    "test:api": "playwright test",
    "test:api:report": "playwright show-report"
  }
}
```

### 3. Helpers

- `src/config/env.ts` — read `process.env.API_BASE_URL`, default timeouts.
- `src/api/client.ts` — export functions that accept `APIRequestContext` and paths.
- `src/helpers/auth.ts` — login and header builders from Step 4.
- `src/data/users.json` — sample payloads for POST and PATCH.

Example client helper:

```typescript
import type { APIRequestContext } from 'PLAYWRIGHT_TEST';

export async function getJson(
  request: APIRequestContext,
  path: string,
  headers?: Record<string, string>,
) {
  const response = await request.get(path, { headers });
  return { response, body: await response.json() };
}
```

### 4. First spec

`tests/health.spec.ts` — smoke GET using config base URL via `playwright.config.ts` `use.baseURL`.

`tests/users/create-user.spec.ts` — POST with data file, assert 201, optional DELETE cleanup.

### 5. Reporting

- Enable HTML reporter in config (below).
- After CI run, upload `playwright-report/` or open locally with `npm run test:api:report`.

### Sample `playwright.config.ts`

```typescript
import { defineConfig } from 'PLAYWRIGHT_TEST';

export default defineConfig({
  testDir: './tests',
  fullyParallel: true,
  retries: process.env.CI ? 1 : 0,
  reporter: [
    ['list'],
    ['html', { outputFolder: 'playwright-report', open: 'never' }],
  ],
  use: {
    baseURL: process.env.API_BASE_URL ?? 'https://jsonplaceholder.typicode.com',
    extraHTTPHeaders: {
      Accept: 'application/json',
    },
  },
  projects: [{ name: 'api', testMatch: '**/*.spec.ts' }],
});
```

### Target folder tree (after scaffold)

```text
playwright-api-framework/
├── src/
│   ├── api/
│   │   └── client.ts
│   ├── config/
│   │   └── env.ts
│   ├── data/
│   │   └── users.json
│   ├── helpers/
│   │   └── auth.ts
│   └── utils/
├── tests/
│   ├── health.spec.ts
│   └── users/
│       └── create-user.spec.ts
├── playwright.config.ts
├── package.json
└── playwright-report/   # generated after run
```

Run `npm run test:api` and confirm green smoke tests before adding full regression coverage.

---

[Index](index.md) | [← Prev](04-assertions-validations-and-authentication.md) | [Next →](06-sdet-learning-path-and-next-steps.md)
