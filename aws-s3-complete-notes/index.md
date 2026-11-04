# AWS S3 complete notes — 18 steps

Formacio study document · Carousel: **AWS S3 complete notes**

Object storage fundamentals through permissions, encryption, lifecycle, replication, events, static hosting, monitoring, Object Lock, CLI/SDK, and production cost design. Steps link in order with text diagrams only (no image assets).

## Learning path

```mermaid
flowchart LR
  subgraph core[Core 1–6]
    S1[1 Intro] --> S2[2 Buckets/keys]
    S2 --> S3[3 Create/manage]
    S3 --> S4[4 Naming/tags]
    S4 --> S5[5 Permissions]
    S5 --> S6[6 Presign/AP]
  end
  subgraph protect[Protection 7–11]
    S7[7 Encryption] --> S8[8 Versioning]
    S8 --> S9[9 Classes]
    S9 --> S10[10 Lifecycle]
    S10 --> S11[11 Replication]
  end
  subgraph ops[Operations 12–18]
    S12[12 Multipart] --> S13[13 Events]
    S13 --> S14[14 Website/CORS]
    S14 --> S15[15 Monitoring]
    S15 --> S16[16 Object Lock]
    S16 --> S17[17 CLI/SDK]
    S17 --> S18[18 Production]
  end
  S6 --> S7
  S11 --> S12
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Introduction to Amazon S3](01-introduction-to-amazon-s3.md) | What S3 is, use cases, durability, and simple user-to-bucket flow. |
| 2 | [Buckets, objects & keys](02-buckets-objects-and-keys.md) | Buckets, keys, prefixes, flat namespace, and object identity. |
| 3 | [Create a bucket & manage objects](03-create-a-bucket-and-manage-objects.md) | Console and CLI create, upload, list, delete, and basic actions. |
| 4 | [Naming, metadata & tags](04-naming-metadata-and-tags.md) | Bucket naming rules, system/user metadata, and tags. |
| 5 | [Permissions & access control](05-permissions-and-access-control.md) | IAM and bucket policies, Block Public Access, ACLs, least privilege. |
| 6 | [Presigned URLs & access points](06-presigned-urls-and-access-points.md) | Temporary object URLs vs named access endpoints for shared data. |
| 7 | [Encryption & data protection](07-encryption-and-data-protection.md) | SSE-S3, SSE-KMS, client-side encryption, HTTPS in transit. |
| 8 | [Versioning & delete markers](08-versioning-and-delete-markers.md) | Version stacks, delete markers, states, and recovery implications. |
| 9 | [S3 storage classes](09-s3-storage-classes.md) | Standard through Glacier and Express One Zone; how to choose. |
| 10 | [S3 lifecycle management](10-s3-lifecycle-management.md) | Transitions, expiration, noncurrent version rules, examples. |
| 11 | [S3 replication](11-s3-replication.md) | SRR/CRR, requirements, batch replication for existing objects. |
| 12 | [Multipart upload & performance](12-multipart-upload-and-performance.md) | Parallel parts, limits, Transfer Acceleration, lifecycle aborts. |
| 13 | [S3 event notifications](13-s3-event-notifications.md) | Lambda, SQS, SNS, EventBridge, filters, idempotent consumers. |
| 14 | [Static website hosting & CORS](14-static-website-hosting-and-cors.md) | Website endpoints, CloudFront pattern, CORS configuration. |
| 15 | [Monitoring, logging & auditing](15-monitoring-logging-and-auditing.md) | CloudWatch, CloudTrail, access logs, Storage Lens. |
| 16 | [Object Lock, retention & recovery](16-object-lock-retention-and-recovery.md) | WORM modes, legal hold, versioning + replication backup pattern. |
| 17 | [S3 with AWS CLI & SDK](17-s3-with-aws-cli-and-sdk.md) | `aws s3` vs `s3api`, Boto3 examples, SDK benefits and security. |
| 18 | [Cost optimization & production design](18-cost-optimization-and-production-design.md) | Cost drivers, checklist, reference architecture, best practices. |
