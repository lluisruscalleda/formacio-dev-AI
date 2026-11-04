# Step 18. Cost Optimization & Production Design

## 1. Main S3 cost areas

| Cost area | Description |
| :--- | :--- |
| **Storage** | GB stored per storage class. |
| **Requests** | PUT, GET, LIST, lifecycle actions. |
| **Retrieval** | Some IA and archive classes. |
| **Data transfer** | Internet and cross-Region egress. |
| **Management** | Analytics, replication, and related features. |

## 2. Cost optimization checklist

- Choose the correct **storage class** for access patterns.
- Use **Intelligent-Tiering** when access is unpredictable.
- **Lifecycle** rules to transition or expire objects.
- Delete **incomplete multipart uploads**.
- **Compress** logs, backups, and bulk data where appropriate.
- Remove unused **versions** via lifecycle.
- Monitor with **S3 Storage Lens** and **cost allocation tags**.

## 3. Production architecture

```mermaid
flowchart TB
  subgraph web[Public web]
    U[Users — Internet] --> R53[Route 53]
    R53 --> CF[CloudFront]
    CF --> PB[S3 bucket — private]
  end
  subgraph app[Internal apps]
    APP[EC2 / ECS / Lambda] --> IAM[IAM role — least privilege]
    IAM --> AP[S3 access point]
    AP --> PB
  end
  PB --> EV[EventBridge / Lambda — process events]
  PB --> REP[Cross-Region replica — DR]
```

**Bucket hardening (typical):**

| Control | Purpose |
| :--- | :--- |
| Encryption SSE-S3 / SSE-KMS | Data protection |
| Versioning | Recovery |
| Access logging | Audit trail |
| Lifecycle | Cost and retention |

## 4. Final best practices

- Block **public access** unless explicitly required.
- **Least privilege** IAM policies and roles.
- **Encryption** at rest and **HTTPS** in transit.
- **Versioning** for critical data.
- **Monitor, audit, test recovery** — CloudTrail, Storage Lens, replicas.

Production quality targets: **Secure · Durable · Scalable · Cost-aware · Observable**

## Takeaway

Design S3 around security, access pattern, recovery, and cost.

---

[← Prev](17-s3-with-aws-cli-and-sdk.md) | [Index](index.md)
