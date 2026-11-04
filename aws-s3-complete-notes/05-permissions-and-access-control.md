# Step 5. Permissions & Access Control

## 1. S3 is private by default

- All buckets and objects are private until access is explicitly granted.
- Grant access with **IAM policies**, **bucket policies**, or **ACLs**.

## 2. IAM policy

- **Identity-based** — attached to users, groups, or roles.
- Controls which S3 actions an identity may perform.
- JSON format.

```json
{
  "Effect": "Allow",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::my-demo-bucket/*"
}
```

## 3. Bucket policy

- **Resource-based** — attached to the bucket.
- Controls access to the bucket and its objects.
- Common for cross-account access or allowing services (e.g. CloudFront).

## 4. Block Public Access

- Safety control against accidental public exposure.
- Can be enabled at **account** and/or **bucket** level.
- Blocks public access via policies, ACLs, and related settings.

## 5. ACLs (Access Control Lists)

- Legacy method to grant read/write to specific AWS accounts.
- Prefer **IAM** and **bucket policies** for most workloads.

## 6. Authorization flow

```mermaid
flowchart TB
  U[User / App — IAM user or role]
  U --> IAM[IAM policy — identity-based]
  IAM --> B[S3 bucket / objects]
  BP[Bucket policy — resource-based] --> B
  BPA[Block Public Access] -.-> B
```

## 7. Best practices

- Follow **least privilege**.
- Use **IAM roles** instead of long-term access keys where possible.
- Review bucket policies and public access regularly.
- Never share AWS credentials.

## Takeaway

Use IAM + bucket policies, and grant only required access.

---

[← Prev](04-naming-metadata-and-tags.md) | [Index](index.md) | [Next →](06-presigned-urls-and-access-points.md)
