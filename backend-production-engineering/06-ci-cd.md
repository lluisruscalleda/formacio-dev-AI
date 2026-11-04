# Step 6. CI/CD

Continuous integration builds and tests every change; continuous delivery/deployment automates promotion to production safely.

## Why it matters

- Operators and backend engineers encounter **ci/cd** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Typical pipeline

```mermaid
flowchart LR
  PR[Pull request] --> CI[Build + test]
  CI --> Art[Container / artifact]
  Art --> Stg[Staging deploy]
  Stg --> Prod[Production deploy]
```

## Key point

Every merge to main should produce a **tested artifact** you could deploy.

## Tip

Keep pipelines fast: parallel tests, cached dependencies, and fail fast on lint/unit tests.

---

[← Prev](05-api-gateways.md) | [Index](index.md) | [Next →](07-docker.md)
