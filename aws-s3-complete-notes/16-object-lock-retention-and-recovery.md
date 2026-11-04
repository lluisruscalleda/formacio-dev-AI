# Step 16. Object Lock, Retention & Recovery

## 1. What is Object Lock?

- **WORM** (Write Once, Read Many) protection.
- Prevents delete or overwrite of object versions for a defined period.
- Requires **versioning** enabled on the bucket.

## 2. Retention modes

| Mode | Description |
| :--- | :--- |
| **Governance** | Protected; authorized users can bypass with special permission. |
| **Compliance** | Cannot be shortened or bypassed, even by root. |

## 3. Legal hold

- Protects a version until the hold is **explicitly removed**.
- No fixed expiry date.

```mermaid
flowchart LR
  V[Object version locked] --> R[Retain until date]
  R --> X[Delete blocked]
```

## 4. Recovery tools

| Tool | Role |
| :--- | :--- |
| **Versioning** | Restore overwritten or deleted data |
| **Delete markers** | Remove marker to expose prior version |
| **Replication** | Copy in another Region |
| **Lifecycle** | Manage old versions and cost |
| **Object Lock** | Ransomware / tamper protection |

## 5. Recommended backup pattern

```mermaid
flowchart LR
  P[Primary bucket — versioning + Object Lock]
  P --> CRR[Cross-Region replication]
  CRR --> R[Recovery bucket — another Region]
```

**Important:** Test retention carefully. Compliance mode is intentionally hard to reverse.

## Takeaway

Versioning recovers data; Object Lock prevents deletion.

---

[← Prev](15-monitoring-logging-and-auditing.md) | [Index](index.md) | [Next →](17-s3-with-aws-cli-and-sdk.md)
