# Step 11. S3 Replication

## 1. What is replication?

- Automatically **copies objects** from a source bucket to a destination bucket.
- Destination can be in the **same** or a **different** Region.

## 2. Types of replication

| Type | Description | Use cases |
| :--- | :--- | :--- |
| **SRR** (Same-Region) | Source and destination in one Region | Compliance, log aggregation, test copies |
| **CRR** (Cross-Region) | Different Regions | Disaster recovery, latency, regional compliance |

## 3. Requirements

- Enable **versioning** on source and destination buckets.
- Create an **IAM role** allowing S3 to replicate.
- Add a **replication rule** (prefix/tag filters optional).

## 4. What can replicate?

- **New objects** after the rule is enabled.
- **Metadata and tags**.
- **Delete-marker replication** (configurable).
- **Existing objects** — use **S3 Batch Replication**, not automatic backfill.

## 5. Architecture

```mermaid
flowchart LR
  S[Source bucket — Region A]
  R[Replication rule + IAM role]
  D[Destination bucket — Region B]
  S --> R --> D
```

## 6. Key notes

- Replication is **asynchronous**.
- Destination may use a **different storage class**.
- Destination may be in a **different AWS account**.
- Monitor status with S3 metrics, CloudWatch, or EventBridge.

## Takeaway

Replication improves resilience, compliance, and regional access.

---

[← Prev](10-s3-lifecycle-management.md) | [Index](index.md) | [Next →](12-multipart-upload-and-performance.md)
