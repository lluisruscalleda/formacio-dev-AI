# Step 14. Static Website Hosting & CORS

## 1. Static website hosting

- S3 can host HTML, CSS, JavaScript, images, and other static assets.
- Does **not** run server-side code (PHP, Python, Node on the server).
- Configure **index document** (`index.html`) and optional **error document** (`error.html`).
- Upload site files and enable **Static website hosting** in bucket properties.

```mermaid
flowchart LR
  BR[Browser] --> EP[S3 website endpoint — HTTP]
  EP --> IDX[index.html and site files]
```

**Note:** Website endpoints use **HTTP only**. Use **CloudFront** for HTTPS, caching, and custom domains.

## 2. Public access

- Website objects must be **readable** (bucket policy or ACL) unless fronted by CloudFront with OAC/OAI.
- Production pattern: **private bucket** + **CloudFront** origin access.
- Do not expose secrets, configs, or private data in public buckets.

## 3. What is CORS?

- **Cross-Origin Resource Sharing** controls browser requests from another origin (domain).
- Specifies which origins may call S3 with methods like GET or PUT.
- CORS does **not** replace IAM — it only affects browser behavior.

```json
{
  "AllowedOrigins": ["https://example.com"],
  "AllowedMethods": ["GET"],
  "AllowedHeaders": ["*"]
}
```

## 4. Common architecture

```mermaid
flowchart LR
  U[User browser] --> R53[Route 53 — example.com]
  R53 --> CF[CloudFront — HTTPS]
  CF --> S3[Private S3 bucket — static files]
```

## Takeaway

S3 stores the site; CloudFront securely delivers it.

---

[← Prev](13-s3-event-notifications.md) | [Index](index.md) | [Next →](15-monitoring-logging-and-auditing.md)
