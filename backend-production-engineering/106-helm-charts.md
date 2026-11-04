# Step 106. Helm Charts

Packages Kubernetes manifests as templated releases with values per environment.

## Why it matters

- Operators and backend engineers encounter **helm charts** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Pin chart versions; test upgrades in staging with `helm diff`.

## Tip

Keep secrets out of values.yaml—use External Secrets or Sealed Secrets.

---

[← Prev](105-terraform.md) | [Index](index.md) | [Next →](107-build-caching.md)
