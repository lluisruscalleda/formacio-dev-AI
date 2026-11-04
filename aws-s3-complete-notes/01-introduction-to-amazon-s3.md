# Step 1. Introduction to Amazon S3

## 1. What is Amazon S3?

- **S3** = Simple Storage Service.
- Stores files as **objects** inside **buckets**.
- Designed for **massive scale, durability, and availability**.

## 2. What can S3 store?

- Images, videos, documents, backups, logs, datasets, static website files.

## 3. Core features

| Feature | Meaning |
| :--- | :--- |
| **Object storage** | Stores any file as an object. |
| **Scalable** | Grows without managing servers. |
| **Durable** | 99.999999999% (11 nines) durability. |
| **Secure** | IAM, policies, and encryption. |
| **Accessible** | Console, CLI, SDK, and API. |

## 4. How S3 works (simple flow)

```mermaid
flowchart LR
  U[User or App] --> B[S3 Bucket]
  B --> O[Objects — files]
  O1[photo.jpg]
  O2[report.pdf]
  O3[backup.zip]
  O --> O1 & O2 & O3
```

## Takeaway

S3 is secure, scalable object storage for almost any file.

---

[Index](index.md) | [Next →](02-buckets-objects-and-keys.md)
