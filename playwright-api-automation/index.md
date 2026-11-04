# API automation with Playwright — 6 steps

Formacio study document · Carousel: **Introduction to API Automation Using Playwright**

Learn to validate backend services with Playwright’s built-in HTTP client: request contexts, HTTP verbs, assertions, authentication patterns, and a maintainable framework layout. Each step adds hands-on labs you can run against public sandboxes such as JSONPlaceholder.

## Learning path

```mermaid
flowchart LR
  S1[Introduction] --> S2[API basics]
  S2 --> S3[HTTP methods]
  S3 --> S4[Assertions and auth]
  S4 --> S5[Framework design]
  S5 --> S6[SDET roadmap]
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Introduction to API automation with Playwright](01-introduction-to-api-automation-with-playwright.md) | Why API automation, Playwright fit, API vs UI, benefits, and the request–response flow. |
| 2 | [Playwright API basics](02-playwright-api-basics.md) | `APIRequestContext`, request parts, GET example, and what to validate. |
| 3 | [HTTP methods in Playwright](03-http-methods-in-playwright.md) | GET, POST, PUT, PATCH, DELETE; samples; tester tips and flow. |
| 4 | [Assertions, validations and authentication](04-assertions-validations-and-authentication.md) | Status, body, schema, timing; Bearer/Basic/API key; positive and negative cases. |
| 5 | [Real-world Playwright API framework](05-real-world-playwright-api-framework.md) | Folder structure, helpers, config, reporting, and interview-ready practices. |
| 6 | [SDET learning path and next steps](06-sdet-learning-path-and-next-steps.md) | Study roadmap and interview talking points—no external CTAs. |

Text-only guide. Use Node.js 18+ and the Playwright Test npm package for the labs. In code samples, `PLAYWRIGHT_TEST` is a placeholder for that package’s import path (install the scoped **playwright/test** dev dependency from npm).
