# Step 7. Docker

Packages an application and its dependencies into immutable images run as isolated containers on shared hosts.

## Why it matters

- Operators and backend engineers encounter **docker** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```dockerfile
# Multi-stage example
FROM golang:1.22 AS build
WORKDIR /src
COPY . .
RUN go build -o /app .

FROM gcr.io/distroless/static-debian12
COPY --from=build /app /app
ENTRYPOINT ["/app"]
```

## Key point

One process per container when possible; use multi-stage builds to keep images small.

## Tip

Pin base image digests in production; scan images for CVEs in CI.

---

[← Prev](06-ci-cd.md) | [Index](index.md) | [Next →](08-kubernetes.md)
