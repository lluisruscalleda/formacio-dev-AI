# Step 12. Multipart Upload & Performance

## 1. What is multipart upload?

- Splits one large object into **smaller parts**.
- Parts upload **in parallel**.
- Failed parts retry without restarting the entire upload.

## 2. Three main steps

| Step | Operation | Description |
| :--- | :--- | :--- |
| 1 | `CreateMultipartUpload` | Start upload; returns `UploadId`. |
| 2 | `UploadPart` | Upload each part with part number. |
| 3 | `CompleteMultipartUpload` | S3 assembles parts into one object. |

```mermaid
flowchart LR
  F[Large file e.g. 1 GB]
  F --> P1[Part 1] & P2[Part 2] & P3[Part 3] & P4[Part 4]
  P1 & P2 & P3 & P4 --> UP[Parallel UploadPart]
  UP --> C[CompleteMultipartUpload]
  C --> O[Complete object in S3]
```

## 3. When to use

- Large files (e.g. **> 100 MB**).
- Unstable networks.
- Required for very large objects (up to **5 TB**).

## 4. Important limits

| Limit | Value |
| :--- | :--- |
| Parts | 1 to 10,000 |
| Part size | 5 MB to 5 GB (last part excepted) |
| Object size | Up to 5 TB |

## 5. Performance tips

- Upload parts in parallel.
- Use **byte-range GET** for large downloads.
- Keep clients in the **same Region** when possible.
- Consider **S3 Transfer Acceleration** for long-distance uploads.
- **Abort** incomplete multipart uploads via lifecycle rules.

```bash
aws s3 cp large.zip s3://my-demo-bucket/
```

## Takeaway

Parallel parts improve speed, retryability, and reliability.

---

[← Prev](11-s3-replication.md) | [Index](index.md) | [Next →](13-s3-event-notifications.md)
