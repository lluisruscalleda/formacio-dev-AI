# Step 17. S3 with AWS CLI & SDK

## 1. AWS CLI setup

1. Install **AWS CLI v2**.
2. Configure a profile (access key, secret, Region, output) — prefer **IAM roles** or short-lived credentials.
3. Verify access.

```bash
aws configure
aws s3 ls
aws s3 mb s3://my-demo-bucket
aws s3 cp report.pdf s3://my-demo-bucket/
aws s3 sync ./site s3://my-demo-bucket/
aws s3 rm s3://my-demo-bucket/report.pdf
```

## 2. High-level vs low-level CLI

| Command | Purpose |
| :--- | :--- |
| `aws s3` | Simple file operations: `cp`, `sync`, `ls`, `rm`. |
| `aws s3api` | Direct S3 API operations and bucket settings. |

## 3. Python SDK example (Boto3)

```python
import boto3

s3 = boto3.client("s3")
s3.upload_file("report.pdf", "my-demo-bucket", "docs/report.pdf")
s3.download_file("my-demo-bucket", "docs/report.pdf", "copy.pdf")
```

## 4. SDK benefits

- Automatic retries.
- Pagination for large listings.
- Presigned URL generation.
- Multipart transfers for large files.
- Native integration in application code.

```mermaid
flowchart LR
  A[Script or app] --> SDK[AWS SDK / CLI]
  SDK --> API[S3 API]
  API --> B[Bucket]
```

## 5. Security notes

- Never hard-code access keys.
- Use IAM roles and least privilege.
- Handle errors and retries in application code.
- Keep SDK versions current.

## Takeaway

CLI automates operations; SDK integrates S3 into applications.

---

[← Prev](16-object-lock-retention-and-recovery.md) | [Index](index.md) | [Next →](18-cost-optimization-and-production-design.md)
