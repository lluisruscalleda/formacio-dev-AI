# Step 2. Buckets, Objects & Keys

## 1. Bucket

- Top-level container for objects.
- Bucket names must be **globally unique** across all AWS accounts.
- Created in **one AWS Region**.

## 2. Object

- The actual file stored in S3, plus metadata.
- Maximum object size: **5 TB**.
- Components:
  - **Data** — file content.
  - **Key** — name or path of the object.
  - **Metadata** — content type, size, last modified, etc.
  - **Optional tags** — key-value labels.

## 3. Object key

- Unique full name of an object inside a bucket.
- Can include path-like segments separated by `/`.
- Example: `photos/2026/beach.jpg`

## 4. Prefixes

- S3 uses a **flat namespace** — there are no real folders.
- Console “folders” are **key prefixes** (common starting part of keys).
- Example prefix: `images/`

## 5. Common terms

| Term | Example |
| :--- | :--- |
| **Bucket** | `my-demo-bucket` |
| **Key** | `images/logo.jpg` |
| **Object URL** | `s3://my-demo-bucket/images/logo.jpg` |
| **Prefix** | `images/` |

## 6. Bucket structure (example)

```mermaid
flowchart TB
  B[S3 Bucket: my-demo-bucket]
  B --> A[images/logo.jpg]
  B --> C[docs/guide.pdf]
  B --> L[logs/app.log]
```

## Takeaway

Bucket + key uniquely identifies an S3 object.

---

[← Prev](01-introduction-to-amazon-s3.md) | [Index](index.md) | [Next →](03-create-a-bucket-and-manage-objects.md)
