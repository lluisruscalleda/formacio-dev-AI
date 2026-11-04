# Step 6 — SDET learning path and next steps

This step replaces promotional “bundle” content with a **study roadmap only**. Work through topics in an order that builds job-ready automation skills—no external links or social CTAs.

## SDET learning path (study roadmap)

Use this checklist as a self-paced curriculum. Pair each topic with small labs and one portfolio project.

| # | Topic | Focus |
|---|--------|--------|
| 1 | Playwright (API and UI) | Request context, fixtures, tracing, combined API-plus-UI flows. |
| 2 | API testing concepts | REST verbs, status codes, contracts, idempotency, error models. |
| 3 | Framework design | Layers: config, data, helpers, specs, reporting (Step 5). |
| 4 | Java for testers | Collections, OOP basics, streams enough to read enterprise tests. |
| 5 | SQL for testers | SELECT, JOIN, aggregates, data setup and validation queries. |
| 6 | TestNG and Maven | Surefire reports, suites, parallel runs, dependency management. |
| 7 | Selenium | WebDriver basics when UI coverage still lives in Java stacks. |
| 8 | REST Assured | JVM API testing alternative; compare with Playwright HTTP client. |
| 9 | Docker and CI/CD | Containerized test runs, pipeline stages, artifacts, gates. |
| 10 | System design basics | Services, queues, caching—enough to test distributed systems intelligently. |
| 11 | Interview preparation | Explain past projects, tradeoffs, and debugging stories clearly. |
| 12 | One real Playwright project | End-to-end repo: API suite, optional UI smoke, README, CI badge in your portfolio. |

### Suggested study order

```mermaid
flowchart TB
  PW[Playwright API plus UI] --> API[API concepts]
  API --> FW[Framework design]
  FW --> JVM[Java TestNG Maven]
  JVM --> WEB[Selenium and REST Assured]
  WEB --> OPS[Docker and CI/CD]
  OPS --> SD[System design basics]
  SD --> INT[Interview prep and capstone project]
```

### How to use this roadmap

- **Depth over breadth:** finish Steps 1–5 of this course, then build one framework repo before jumping to every row in the table.
- **Evidence:** keep a public or sample repo with passing CI and a short architecture note in the README.
- **Balance:** allocate time to SQL and data checks—many SDET interviews ask how you validate backend state.

## Interview talking points (from framework design)

When interviewers ask how you structure automation, tie answers to concrete decisions:

| Theme | What to say |
|-------|-------------|
| Architecture | Config and auth live outside specs; helpers encode API knowledge once. |
| Scalability | New services add helper modules and spec folders, not duplicated HTTP code. |
| Debugging | Reproduce with trace, log status and response body, compare to contract docs. |
| Maintainability | Stable selectors for UI; stable endpoints and schemas for API; data factories for setup. |
| Execution flow | Config → build request → send → assert → report → cleanup—same story as Step 5. |

### Sample prompts to rehearse

- “Walk me through a failing API test you fixed in CI.”
- “How do you avoid flaky tests when data is shared between cases?”
- “When would you choose API tests over UI tests for a release gate?”
- “How do you store secrets and environment URLs safely?”

## Key takeaway

Treat this roadmap as a **multi-month study plan**, not a single weekend. Master Playwright API automation and framework layout first, then widen into Java, SQL, pipelines, and interview storytelling.

## Hands-on — next actions for you

1. Complete the Step 5 scaffold and add three regression specs for one real service you use at work or in a demo API.
2. Add one UI smoke test in the same Playwright project to show mixed-layer coverage.
3. Write a one-page “framework README” describing folders, how to run tests, and how CI publishes the HTML report.
4. Schedule mock interviews using the talking points table above.

---

[Index](index.md) | [← Prev](05-real-world-playwright-api-framework.md)
