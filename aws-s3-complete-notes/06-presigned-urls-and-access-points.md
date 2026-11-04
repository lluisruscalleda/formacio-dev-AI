# Step 6. Presigned URLs & Access Points

## 1. Presigned URLs

- Temporary permission to **upload or download** one specific object.
- Created by a trusted IAM user, role, or application using the creator’s permissions.
- **Expires** after a chosen duration (minutes or hours).

**Use cases:**

- Private download link for a file.
- Direct browser upload to S3.
- Temporary sharing with external users.

```mermaid
flowchart LR
  A[App — trusted identity] --> G[Generate presigned URL]
  G --> U[User download / upload]
  U --> O[S3 object]
  G -. expires .-> O
```

```bash
aws s3 presign s3://my-demo-bucket/report.pdf --expires-in 3600
```

## 2. S3 Access Points

- Named endpoints for **shared datasets**.
- Each access point has its **own policy**.
- Simplifies access for different apps or teams.
- Can restrict access through a **VPC**.

```mermaid
flowchart TB
  AP1[Analytics app] --> AAP[Analytics access point]
  AP2[Mobile app] --> MAP[Mobile access point]
  AAP --> SB[Shared bucket — e.g. company-assets]
  MAP --> SB
```

## 3. Comparison

| Feature | Presigned URL | Access Point |
| :--- | :--- | :--- |
| **Purpose** | Temporary access to one object | Reusable endpoint for datasets |
| **Permissions** | Creator’s IAM permissions | Dedicated access point policy |
| **Duration** | Expires after set time | Policy-controlled (no URL expiry) |
| **Use case** | Share one object | Scale access for teams/apps |
| **Scope** | Single object | Prefix or whole bucket |

## Takeaway

Presigned URL = temporary sharing. Access Point = scalable access management.

---

[← Prev](05-permissions-and-access-control.md) | [Index](index.md) | [Next →](07-encryption-and-data-protection.md)
