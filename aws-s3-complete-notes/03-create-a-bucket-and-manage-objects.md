# Step 3. Create a Bucket & Manage Objects

## 1. Create bucket (console)

1. Open the Amazon S3 console.
2. Choose **Create bucket**.
3. Enter a globally unique bucket name.
4. Select the AWS Region.
5. Keep **Block Public Access** enabled (recommended).
6. Choose **Create bucket**.

```mermaid
flowchart TD
  A[Amazon S3 Console] --> B[Create bucket]
  B --> C["Enter name e.g. my-demo-bucket"]
  C --> D["Select Region e.g. us-east-1"]
  D --> E[Block Public Access — keep enabled]
  E --> F[Create bucket]
```

## 2. Upload object

1. Open the bucket.
2. Choose **Upload**.
3. Add a file or folder (drag and drop supported).
4. Review settings (storage class, permissions).
5. Choose **Upload**.

## 3. Basic object actions

| Action | Description |
| :--- | :--- |
| **Download** | Copy object to your computer. |
| **Copy** | Duplicate within or across buckets. |
| **Move** | Copy to new location and delete original. |
| **Rename** | Copy with new key, then delete old object. |
| **Delete** | Remove object from bucket. |

## 4. AWS CLI examples

```bash
aws s3 mb s3://my-demo-bucket
aws s3 cp notes.pdf s3://my-demo-bucket/
aws s3 ls s3://my-demo-bucket/
aws s3 rm s3://my-demo-bucket/notes.pdf
```

## 5. Process flow

```mermaid
flowchart LR
  CB[Create bucket] --> UP[Upload file]
  UP --> ST[Store object]
  ST --> DL[Download / Delete]
```

## 6. Important note

Keep bucket names lowercase. Never make a bucket public unless required.

## Takeaway

Console for learning; CLI and SDK for automation.

---

[← Prev](02-buckets-objects-and-keys.md) | [Index](index.md) | [Next →](04-naming-metadata-and-tags.md)
