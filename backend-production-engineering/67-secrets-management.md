# Step 67. Secrets Management

Stores API keys and passwords in vaults (HashiCorp Vault, AWS Secrets Manager) with rotation and audit.

## Why it matters

- Operators and backend engineers encounter **secrets management** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Never commit secrets to git; inject at runtime via env or sidecars.

## Tip

Short-lived credentials beat long-lived static keys.

---

[← Prev](66-observability.md) | [Index](index.md) | [Next →](68-iam.md)
