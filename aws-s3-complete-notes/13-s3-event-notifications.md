# Step 13. S3 Event Notifications

## 1. What are S3 events?

- S3 can notify other services when bucket events occur.
- Enables **event-driven** automation.

## 2. Common events

- Object **created** (upload).
- Object **removed** (delete).
- Object **restored** from archive.
- **Replication** events.

## 3. Destinations

| Service | Description |
| :--- | :--- |
| **Lambda** | Run code immediately. |
| **SQS** | Queue events for reliable processing. |
| **SNS** | Fan out to subscribers. |
| **EventBridge** | Route with advanced rules. |

```mermaid
flowchart LR
  U[User uploads image.jpg] --> B[S3 bucket]
  B --> N[Event notification]
  N --> L[Lambda]
  N --> Q[SQS]
  N --> S[SNS]
  N --> E[EventBridge]
```

## 4. Filters

- Prefix filter — e.g. `uploads/`.
- Suffix filter — e.g. `.jpg`.
- Reduces unnecessary triggers.

## 5. Important notes

- Delivery is **at least once** — design **idempotent** consumers.
- **Event order is not guaranteed**.
- Destination **resource policy** must allow S3 to publish.

## 6. Example flow

```mermaid
flowchart LR
  A[Upload invoice.pdf] --> B[Lambda processes file]
  B --> C[Metadata stored in database]
```

## Takeaway

S3 events turn file changes into automated workflows.

---

[← Prev](12-multipart-upload-and-performance.md) | [Index](index.md) | [Next →](14-static-website-hosting-and-cors.md)
