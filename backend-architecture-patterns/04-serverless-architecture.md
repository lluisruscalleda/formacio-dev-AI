# Step 4. Serverless architecture

## What it is

Business logic runs in **short-lived functions** managed by a cloud provider. HTTP traffic often enters via an **API gateway**; functions also run on **event triggers** (object uploads, queue messages, scheduled cron).

## Diagram

```mermaid
flowchart TB
  C[Client] --> GW[API Gateway]
  GW --> FN["Function\n(cloud runtime)"]
  FN --> DB[(Database)]
  TRG["Event trigger\n(S3, queue, cron)"] --> FN
```

## When to use

- Spiky or unpredictable traffic where you pay per invocation.
- Small, stateless tasks (webhooks, image transforms, ETL steps).
- You want the provider to handle patching, scaling, and capacity for the compute layer.

## Pros and cons

| Pros | Cons |
|------|------|
| No server patching for function runtime | Cold starts and timeout limits |
| Auto-scale to zero or high volume | Vendor-specific APIs and limits |
| Good fit for event pipelines | Long-running or stateful workloads need design |
| Fast time-to-market for glue code | Observability and local dev differ from VMs |

## Real-world example

**Image resize on upload:** An S3 `ObjectCreated` event invokes a Lambda function that generates thumbnails and writes metadata to DynamoDB. No always-on servers; cost tracks actual uploads.

## Top technologies

| Technology | How it supports the key point |
|------------|-------------------------------|
| **AWS Lambda** / **Google Cloud Functions** / **Azure Functions** | Managed functions; scale to zero and per-invocation billing. |
| **API Gateway** / **HTTP Cloud Functions** | HTTP entry without running your own load balancers. |
| **Amazon S3** / **GCS** + event notifications | Trigger processing on upload (images, logs, ETL). |
| **Amazon DynamoDB** / **Firestore** | Serverless-friendly data stores for short function lifetimes. |
| **AWS EventBridge** / **Cloud Scheduler** | Cron and event routing (webhooks, bus rules). |
| **Serverless Framework** / **SAM** / **Terraform** | IaC for functions, IAM, triggers, and dead-letter queues. |

## Key point

Serverless is a **hosting and scaling model**; you still need solid architecture for data, security, and failure handling.

---

[Index](index.md) | [← Prev](03-event-driven-architecture.md) | [Next →](05-layered-n-tier-architecture.md)
