# Step 7. Encryption & Data Protection

## 1. Encryption at rest

- New S3 uploads can be encrypted automatically.
- Protects stored object data on disk.

## 2. Server-side encryption

| Method | Key management | Description |
| :--- | :--- | :--- |
| **SSE-S3** | Keys managed by S3 | Simple default choice. |
| **SSE-KMS** | Keys in AWS KMS | Audit, permissions, key control. |
| **DSSE-KMS** | Two encryption layers | Higher compliance needs. |

## 3. Client-side encryption

- Encrypt data **before** upload.
- Your application manages keys and decryption.

## 4. Encryption in transit

- Use **HTTPS/TLS** when uploading or downloading objects.

```mermaid
flowchart LR
  C[Application client] -->|HTTPS / TLS| B[S3 bucket]
  B --> E[Encrypted object at rest]
```

## 5. Best practices

- Use HTTPS for all uploads and downloads.
- Restrict KMS key access with IAM policies.
- Enable **bucket key** with SSE-KMS when appropriate.
- Never expose encryption keys in code or repositories.

## Takeaway

**At rest** = stored data. **In transit** = moving data.

---

[← Prev](06-presigned-urls-and-access-points.md) | [Index](index.md) | [Next →](08-versioning-and-delete-markers.md)
