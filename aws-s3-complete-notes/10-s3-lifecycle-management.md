# Step 10. S3 Lifecycle Management

## 1. What is a lifecycle rule?

- Automates object **transitions** and **expiration**.
- Reduces storage cost and manual cleanup.

## 2. Rule components

| Component | Description |
| :--- | :--- |
| **Scope** | Bucket-wide, prefix, or tags. |
| **Transition** | Move to another storage class after N days. |
| **Expiration** | Delete objects after N days. |
| **Noncurrent actions** | Manage older versions in versioned buckets. |

## 3. Example policy timeline

```mermaid
flowchart LR
  D0[Day 0 — S3 Standard]
  D30[Day 30 — Standard-IA]
  D90[Day 90 — Glacier Flexible]
  D365[Day 365 — Expire]
  D0 --> D30 --> D90 --> D365
```

## 4. Versioned bucket actions

- Transition **noncurrent** versions to cheaper classes.
- Permanently delete old noncurrent versions.
- Remove expired **delete markers** when eligible.

## 5. Example use cases

- Archive application logs.
- Delete temporary uploads.
- Retain backups for compliance.
- Clean **incomplete multipart uploads**.

**Example rule (prefix `logs/`):**

| Day | Action |
| :--- | :--- |
| 30 | Transition to Standard-IA |
| 90 | Transition to Glacier |
| 365 | Expire object |

## Takeaway

Lifecycle rules automatically balance retention and cost.

---

[← Prev](09-s3-storage-classes.md) | [Index](index.md) | [Next →](11-s3-replication.md)
