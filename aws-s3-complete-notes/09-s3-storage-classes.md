# Step 9. S3 Storage Classes

## 1. Storage class comparison

| Storage class | Best for | Access |
| :--- | :--- | :--- |
| **S3 Standard** | Frequently accessed data | Milliseconds |
| **Intelligent-Tiering** | Unknown or changing access | Milliseconds |
| **Standard-IA** | Infrequent, multi-AZ data | Milliseconds |
| **One Zone-IA** | Re-creatable, single-AZ data | Milliseconds |
| **Glacier Instant Retrieval** | Archive with instant access | Milliseconds |
| **Glacier Flexible Retrieval** | Archive and backups | Minutes to hours |
| **Glacier Deep Archive** | Long-term lowest-cost archive | Hours |
| **S3 Express One Zone** | Very high performance in one AZ | Single-digit ms |

## 2. How to choose

| Access pattern | Recommended class |
| :--- | :--- |
| Frequent access | S3 Standard |
| Unknown / changing | Intelligent-Tiering |
| Infrequent, instant retrieval | Standard-IA or One Zone-IA |
| Long-term archive | Glacier (Instant / Flexible / Deep) |
| Latency-sensitive, high throughput | S3 Express One Zone |

## 3. Cost / access spectrum

```mermaid
flowchart LR
  F[Frequent and fast — higher cost]
  I[Infrequent — medium cost]
  A[Archive — lowest storage cost]
  F --> I --> A
```

## 4. Important notes

- Retrieval fees and **minimum storage durations** may apply (especially Glacier).
- Storage class is set **per object** at upload or via lifecycle transition.
- **Lifecycle rules** can move objects between classes automatically.

## Takeaway

Choose by access frequency, retrieval speed, resilience, and cost.

---

[← Prev](08-versioning-and-delete-markers.md) | [Index](index.md) | [Next →](10-s3-lifecycle-management.md)
