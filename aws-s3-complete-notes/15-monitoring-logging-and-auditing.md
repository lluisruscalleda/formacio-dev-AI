# Step 15. Monitoring, Logging & Auditing

## 1. Amazon CloudWatch

- Tracks metrics: requests, latency, errors.
- Dashboards and alarms.
- Some S3 request metrics require explicit enablement.

## 2. AWS CloudTrail

- Records **S3 API** activity.
- Management events in event history by default.
- Configure **data events** for object-level calls (`GetObject`, `PutObject`, etc.).

## 3. Server access logging

- Detailed request records delivered to a **destination bucket**.
- Used for security and access analysis.

## 4. S3 Storage Lens

- Organization-wide visibility into usage, activity, and optimization.

## 5. Feature comparison

| Feature | Purpose |
| :--- | :--- |
| **CloudWatch** | Metrics and alarms |
| **CloudTrail** | Who called which API and when |
| **Access logs** | Detailed bucket request records |
| **Storage Lens** | Trends and recommendations |

```mermaid
flowchart TB
  B[S3 bucket]
  B --> CW[CloudWatch — metrics and alarms]
  B --> CT[CloudTrail — API activity]
  B --> AL[Access log bucket — request records]
  B --> SL[Storage Lens — usage and optimization]
```

## 6. Good practices

- Alarm on **4xx/5xx** spikes.
- Protect and retain audit logs for compliance.
- Store logs in a **separate** bucket.
- Review public access and encryption regularly.

## Takeaway

Metrics show health; logs explain activity.

---

[← Prev](14-static-website-hosting-and-cors.md) | [Index](index.md) | [Next →](16-object-lock-retention-and-recovery.md)
