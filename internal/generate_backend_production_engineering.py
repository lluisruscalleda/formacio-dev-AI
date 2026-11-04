#!/usr/bin/env python3
"""Generate backend-production-engineering Formacio markdown from topic metadata."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "backend-production-engineering"

# (title, slug_suffix, description, key_point, tip, extra_md)
# extra_md may include ## Diagram, ## Example, etc.

PARTS = [
    (
        "Traffic, platforms & resilience",
        "Core patterns for handling load, deploying software, and surviving failures.",
        1,
        19,
    ),
    (
        "Messaging, data & distributed consistency",
        "Queues, realtime APIs, database scaling, and concurrency in distributed systems.",
        20,
        41,
    ),
    (
        "Runtime, scale, cache & release",
        "Memory, scaling strategies, CDNs, feature flags, and safe deployments.",
        42,
        59,
    ),
    (
        "Observability, security & schema evolution",
        "SRE signals, identity and app security, and controlled database change.",
        60,
        82,
    ),
    (
        "Reliability, performance & networking",
        "DR, cost, serverless tradeoffs, latency, and protocol choices.",
        83,
        101,
    ),
    (
        "Versioning, IaC & incident response",
        "API and semver discipline, Terraform/Helm, build hygiene, and operating production.",
        102,
        111,
    ),
]

TOPICS: list[tuple[str, str, str, str, str, str]] = [
    (
        "Rate Limiting",
        "rate-limiting",
        "Controls how many requests a client or tenant may send in a time window so abusive or accidental traffic cannot overwhelm your service.",
        "Limit at the edge (gateway or CDN) and again on hot paths; return **429** with **Retry-After** when possible.",
        "Use token bucket or sliding window for burst-friendly APIs; separate limits for auth vs anonymous traffic.",
        """## Example (Express + in-memory token bucket sketch)

```javascript
// Pseudocode: prefer Redis/API gateway in production
function allow(key, limit, windowMs) {
  const bucket = getBucket(key);
  refill(bucket, limit, windowMs);
  if (bucket.tokens >= 1) { bucket.tokens -= 1; return true; }
  return false;
}
```

## Diagram

```mermaid
flowchart LR
  Client --> GW[API Gateway / WAF]
  GW -->|429 if over quota| Client
  GW --> App[Application]
```""",
    ),
    (
        "Caching",
        "caching",
        "Stores frequently read data closer to the consumer (in-process, Redis, or CDN) to cut latency and database load.",
        "Cache **read-heavy, relatively stable** data; always define TTL and invalidation before you cache.",
        "Cache-aside is the default pattern: read cache → on miss load DB → populate cache.",
        """## Patterns

| Pattern | Use when |
|---------|----------|
| Cache-aside | App manages cache explicitly |
| Read-through | Cache library loads on miss |
| Write-through | Writes go to cache and backing store together |

```python
def get_user(user_id):
    hit = redis.get(f"user:{user_id}")
    if hit:
        return json.loads(hit)
    user = db.fetch_user(user_id)
    redis.setex(f"user:{user_id}", 300, json.dumps(user))
    return user
```""",
    ),
    (
        "Load Balancing",
        "load-balancing",
        "Distributes incoming requests across multiple healthy backend instances so no single server bears all traffic.",
        "Combine health checks with **session affinity only when required** (sticky sessions complicate deploys).",
        "Round-robin is fine for homogeneous workers; use least-connections when request duration varies widely.",
        """```mermaid
flowchart TB
  LB[Load balancer]
  LB --> A[App 1]
  LB --> B[App 2]
  LB --> C[App 3]
```""",
    ),
    (
        "Reverse Proxies",
        "reverse-proxies",
        "A server that terminates client connections and forwards requests to upstream apps—often adding TLS, compression, and routing.",
        "Nginx/Envoy in front of app servers centralizes TLS, routing, and rate limits.",
        "Terminate TLS at the proxy; use HTTP/2 between client and proxy, keep HTTP/1.1 or HTTP/2 to upstreams as needed.",
        "",
    ),
    (
        "API Gateways",
        "api-gateways",
        "Single entry point for clients that handles routing, auth, throttling, request transformation, and sometimes aggregation.",
        "Put cross-cutting concerns (auth, rate limits, WAF rules) in the gateway—not duplicated in every service.",
        "Avoid turning the gateway into a second monolith; keep business logic in services.",
        "",
    ),
    (
        "CI/CD",
        "ci-cd",
        "Continuous integration builds and tests every change; continuous delivery/deployment automates promotion to production safely.",
        "Every merge to main should produce a **tested artifact** you could deploy.",
        "Keep pipelines fast: parallel tests, cached dependencies, and fail fast on lint/unit tests.",
        """## Typical pipeline

```mermaid
flowchart LR
  PR[Pull request] --> CI[Build + test]
  CI --> Art[Container / artifact]
  Art --> Stg[Staging deploy]
  Stg --> Prod[Production deploy]
```""",
    ),
    (
        "Docker",
        "docker",
        "Packages an application and its dependencies into immutable images run as isolated containers on shared hosts.",
        "One process per container when possible; use multi-stage builds to keep images small.",
        "Pin base image digests in production; scan images for CVEs in CI.",
        """```dockerfile
# Multi-stage example
FROM golang:1.22 AS build
WORKDIR /src
COPY . .
RUN go build -o /app .

FROM gcr.io/distroless/static-debian12
COPY --from=build /app /app
ENTRYPOINT ["/app"]
```""",
    ),
    (
        "Kubernetes",
        "kubernetes",
        "Orchestrates containers across a cluster: scheduling, scaling, networking, secrets, and rolling updates.",
        "Declare desired state in manifests; controllers reconcile pods, services, and ingress.",
        "Set resource requests/limits; use liveness vs readiness probes correctly (see steps 56–57).",
        "",
    ),
    (
        "Service Discovery",
        "service-discovery",
        "Lets services find each other by logical name instead of hard-coded IPs as instances scale up and down.",
        "Prefer DNS or a registry (Kubernetes Services, Consul, cloud LB) over static host lists.",
        "Health-aware discovery avoids routing to crashed instances.",
        "",
    ),
    (
        "Circuit Breakers",
        "circuit-breakers",
        "Stops calling a failing dependency after a threshold, giving it time to recover and protecting your own latency and threads.",
        "Open the circuit on sustained errors; half-open with probe requests before fully closing.",
        "Pair breakers with timeouts—without a timeout, threads still block.",
        """```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: failure threshold
  Open --> HalfOpen: after cooldown
  HalfOpen --> Closed: probe succeeds
  HalfOpen --> Open: probe fails
```""",
    ),
    (
        "Timeouts",
        "timeouts",
        "Upper bound on how long a caller waits for an operation; prevents hung requests from tying up resources indefinitely.",
        "Set timeouts **end-to-end** from client through each hop; the slowest unset hop wins.",
        "Deadline propagation (gRPC metadata, `context.WithDeadline`) keeps nested calls aligned.",
        "",
    ),
    (
        "Retries",
        "retries",
        "Re-attempts failed operations when failures may be transient (network blip, 503 from overloaded peer).",
        "Retry only **idempotent** operations or when you have deduplication keys.",
        "Cap retry count; combine with jittered backoff (see step 13).",
        "",
    ),
    (
        "Exponential Backoff",
        "exponential-backoff",
        "Increases delay between retries exponentially (often with jitter) so recovering systems are not hammered.",
        "Full jitter (`sleep = random(0, min(cap, base * 2**attempt))`) reduces thundering herds.",
        "Retry budgets at the client and max concurrency limits at the server work together.",
        "",
    ),
    (
        "Idempotency",
        "idempotency",
        "Repeating the same request produces the same result—critical for safe retries and duplicate delivery from queues.",
        "Use **idempotency keys** (header or message ID) stored until the operation completes.",
        "PUT and DELETE are idempotent by HTTP semantics; POST usually needs an explicit key.",
        """```http
POST /payments HTTP/1.1
Idempotency-Key: 7b3e8c1a-2f4d-4e9a-b1c0-123456789abc
```""",
    ),
    (
        "Message Queues",
        "message-queues",
        "Buffers work between producers and consumers so systems can decouple, absorb spikes, and process asynchronously.",
        "Choose at-least-once vs exactly-once semantics deliberately; both have operational cost.",
        "Visibility timeout and consumer ack model define when a message becomes visible again.",
        "",
    ),
    (
        "Pub/Sub",
        "pub-sub",
        "Publishers emit events to a topic; many subscribers receive copies without knowing each other.",
        "Great for fan-out notifications; not a drop-in replacement for task queues with competing consumers.",
        "Ordering guarantees are per partition/key—document them for subscribers.",
        "",
    ),
    (
        "Event-Driven Architecture",
        "event-driven-architecture",
        "Services communicate by publishing and reacting to events instead of synchronous chains of RPC calls.",
        "Design events as facts (`OrderPlaced`) not commands (`CreateOrder`) when possible.",
        "Add schema versioning and dead-letter handling early (steps 20, 102).",
        "",
    ),
    (
        "Distributed Transactions",
        "distributed-transactions",
        "Attempts to keep data consistent across multiple services or databases in one atomic unit—hard at scale.",
        "Two-phase commit (2PC) is fragile across unreliable networks; prefer sagas for most microservice flows.",
        "Ask whether you need **strong** cross-service consistency or can accept eventual consistency.",
        "",
    ),
    (
        "Saga Pattern",
        "saga-pattern",
        "Coordinates a long-running business process with local transactions and compensating actions if a step fails.",
        "Each step has a **compensating transaction** (e.g. cancel reservation if payment fails).",
        "Orchestration (central coordinator) vs choreography (events only)—pick based on visibility needs.",
        """```mermaid
sequenceDiagram
  participant O as Order svc
  participant P as Payment svc
  O->>P: Charge
  P-->>O: Failed
  O->>O: Compensate inventory
```""",
    ),
    (
        "Dead Letter Queues",
        "dead-letter-queues",
        "Holds messages that failed processing after max retries so operators can inspect, fix, and replay safely.",
        "Alert on DLQ depth; never let poison messages spin forever in the main queue.",
        "Log failure reason and original payload metadata when moving to DLQ.",
        "",
    ),
    (
        "Cron Jobs",
        "cron-jobs",
        "Schedules recurring tasks (reports, cleanups, sync jobs) at fixed times or intervals.",
        "Run cron in Kubernetes as CronJob with concurrency policy `Forbid` when overlap is dangerous.",
        "Use distributed locks if multiple schedulers could fire the same job (step 38).",
        "",
    ),
    (
        "WebSockets",
        "websockets",
        "Full-duplex persistent connection between client and server for low-latency push and interactive apps.",
        "Ideal for chat, live dashboards, and collaborative editing.",
        "Plan reconnect with exponential backoff and server-side session rehydration.",
        "",
    ),
    (
        "Long Polling",
        "long-polling",
        "Client requests data; server holds the connection open until new data exists or a timeout occurs.",
        "Simpler than WebSockets through some proxies; higher overhead than SSE for one-way push.",
        "Set proxy/load-balancer idle timeouts above your long-poll duration.",
        "",
    ),
    (
        "Server-Sent Events",
        "server-sent-events",
        "One-way HTTP stream from server to browser using `text/event-stream`—lighter than WebSockets for feeds.",
        "Built-in auto-reconnect in browsers; good for notifications and live logs.",
        "Not for bidirectional binary traffic—use WebSockets or WebRTC instead.",
        "",
    ),
    (
        "Database Indexing",
        "database-indexing",
        "Data structures (B-tree, hash, GIN, etc.) that speed up lookups at the cost of write overhead and storage.",
        "Index columns used in **WHERE, JOIN, ORDER BY**—verify with `EXPLAIN`.",
        "Too many indexes slow writes; composite index column order matters.",
        """```sql
CREATE INDEX idx_orders_user_created ON orders (user_id, created_at DESC);
EXPLAIN ANALYZE SELECT * FROM orders WHERE user_id = 42 ORDER BY created_at DESC LIMIT 20;
```""",
    ),
    (
        "Query Optimization",
        "query-optimization",
        "Tuning SQL and ORM queries to minimize rows scanned, sort cost, and round trips.",
        "Measure with execution plans and slow-query logs before guessing.",
        "Select only needed columns; avoid functions on indexed columns in predicates.",
        "",
    ),
    (
        "N+1 Queries",
        "n-plus-one-queries",
        "One query loads a list, then N additional queries load related rows—classic ORM performance trap.",
        "Fix with joins, `IN (...)` batch loads, or dataloaders in GraphQL.",
        "Enable SQL logging in staging to catch N+1 before production.",
        "",
    ),
    (
        "Connection Pooling",
        "connection-pooling",
        "Reuses a bounded set of DB connections instead of opening a new TCP session per request.",
        "Pool size should match DB capacity—too many app instances × large pools exhaust `max_connections`.",
        "Set connection max lifetime below DB/network idle timeouts.",
        "",
    ),
    (
        "Read Replicas",
        "read-replicas",
        "Copies of primary data serve read traffic while writes go to the leader.",
        "Route analytics and heavy reads to replicas; accept replication lag for those paths.",
        "Never assume read-your-writes on a replica without routing or sync wait.",
        "",
    ),
    (
        "Sharding",
        "sharding",
        "Splits data across multiple databases by a shard key so each node holds a subset of rows.",
        "Choose a key with even distribution and minimal cross-shard queries.",
        "Resharding is painful—plan capacity and key design early.",
        "",
    ),
    (
        "Partitioning",
        "partitioning",
        "Divides one logical table into physical segments (by range, hash, or list) inside one database cluster.",
        "Time-based partitions simplify archival and pruning of old data.",
        "Partition pruning requires predicates on the partition key in queries.",
        "",
    ),
    (
        "Replication",
        "replication",
        "Copies data from a primary to one or more replicas for availability, read scale, or DR.",
        "Understand synchronous vs asynchronous replication tradeoffs for durability vs latency.",
        "Monitor replication lag; alert before lag breaks SLAs.",
        "",
    ),
    (
        "Leader Election",
        "leader-election",
        "Ensures one node in a cluster acts as coordinator for writes or scheduled work at a time.",
        "Use etcd, ZooKeeper, or cloud leases with TTL and heartbeats.",
        "Split-brain happens if quorum and fencing are ignored.",
        "",
    ),
    (
        "CAP Theorem",
        "cap-theorem",
        "During a network partition, a distributed system must choose between strong consistency (C) and availability (A) for operations.",
        "CP systems (many consensus stores) vs AP systems (DNS, Cassandra tunable)—design for your partition behavior.",
        "CAP describes partition behavior, not a excuse to skip monitoring.",
        "",
    ),
    (
        "Eventual Consistency",
        "eventual-consistency",
        "Replicas converge to the same state over time without guaranteeing immediate reads see the latest write.",
        "Expose version vectors or timestamps when users must resolve conflicts.",
        "UI copy and product flows should tolerate brief staleness on reads.",
        "",
    ),
    (
        "Optimistic Locking",
        "optimistic-locking",
        "Assumes conflicts are rare: read version, update only if version unchanged at commit time.",
        "Common pattern: `UPDATE ... WHERE id = ? AND version = ?`.",
        "Retry on conflict for user-facing flows with clear messaging.",
        "",
    ),
    (
        "Pessimistic Locking",
        "pessimistic-locking",
        "Locks rows or resources up front (`SELECT FOR UPDATE`) to prevent concurrent conflicting writes.",
        "Use for high-contention resources (inventory, seat booking).",
        "Keep lock duration short to avoid deadlocks (step 40).",
        "",
    ),
    (
        "Distributed Locks",
        "distributed-locks",
        "Mutual exclusion across processes using Redis Redlock, DynamoDB conditional writes, or etcd leases.",
        "Locks must have TTL and fencing tokens to avoid stale lock holders writing.",
        "Prefer idempotent design over global locks when possible.",
        "",
    ),
    (
        "Race Conditions",
        "race-conditions",
        "Outcome depends on unpredictable ordering of concurrent operations—often bugs in counters and check-then-act logic.",
        "Use atomic operations, transactions, or compare-and-swap.",
        "Stress-test with parallel tests and chaos on shared resources.",
        "",
    ),
    (
        "Deadlocks",
        "deadlocks",
        "Two or more transactions wait on each other’s locks forever unless the DB detects and aborts one.",
        "Acquire locks in a consistent global order across code paths.",
        "Keep transactions short; index foreign keys to reduce lock scope.",
        "",
    ),
    (
        "Memory Leaks",
        "memory-leaks",
        "Process memory grows because objects are retained unintentionally (listeners, caches, globals).",
        "Profile heap in staging; watch RSS in production dashboards.",
        "In long-running services, bound cache size and unregister event handlers.",
        "",
    ),
    (
        "Garbage Collection",
        "garbage-collection",
        "Runtime reclaims unused memory automatically (JVM, Go, .NET)—tuning affects latency pauses.",
        "Watch GC pause times alongside P99 latency (steps 93–94).",
        "Avoid allocating in hot loops when profiling shows GC pressure.",
        "",
    ),
    (
        "Thread Safety",
        "thread-safety",
        "Code behaves correctly when multiple threads access shared mutable state concurrently.",
        "Prefer immutability and message passing over shared locks.",
        "Document which types are safe for concurrent use in your language/runtime.",
        "",
    ),
    (
        "Backpressure",
        "backpressure",
        "Slows producers when consumers cannot keep up—prevents unbounded queues from exhausting memory.",
        "Reactive streams, bounded channels, and HTTP 503 with retry signal backpressure.",
        "Measure queue depth; alert before OOM kills workers.",
        "",
    ),
    (
        "Autoscaling",
        "autoscaling",
        "Automatically adds or removes instances based on CPU, memory, queue depth, or custom metrics.",
        "Scale on **work metrics** (queue lag, RPS) not CPU alone for I/O-bound services.",
        "Cool-down periods prevent flapping; test scale-down behavior.",
        "",
    ),
    (
        "Horizontal Scaling",
        "horizontal-scaling",
        "Adds more machines or pods to handle load—requires stateless app tier or externalized session state.",
        "Design for **shared-nothing** workers behind a load balancer.",
        "Move sessions and uploads to Redis/S3 before scaling out.",
        "",
    ),
    (
        "Vertical Scaling",
        "vertical-scaling",
        "Increases CPU/RAM on a single node—simple but hits hardware ceilings.",
        "Good first step for databases before sharding complexity.",
        "Watch single-node failure blast radius when vertical scale is your only strategy.",
        "",
    ),
    (
        "CDN",
        "cdn",
        "Geographically distributed edge caches serve static and cacheable dynamic content closer to users.",
        "Cache static assets with long TTL and fingerprinted filenames.",
        "Use CDN for TLS termination and DDoS absorption at the edge (step 75).",
        "",
    ),
    (
        "Edge Caching",
        "edge-caching",
        "Stores responses at PoPs near users—subset of CDN strategy for HTML fragments and API GETs.",
        "Respect `Cache-Control` and surrogate keys for purge.",
        "Do not cache personalized responses without `Vary` or private cache directives.",
        "",
    ),
    (
        "Cache Invalidation",
        "cache-invalidation",
        "Removing or updating stale cached entries when underlying data changes—famously hard to get right.",
        "Prefer TTL + event-driven purge over infinite-lived keys.",
        "Surrogate-key purging lets you invalidate all pages for a product in one call.",
        "",
    ),
    (
        "Feature Flags",
        "feature-flags",
        "Toggle behavior at runtime without redeploying—enables gradual rollout and kill switches.",
        "Keep flag evaluation fast; default to safe off states.",
        "Remove stale flags to avoid combinatorial test explosion.",
        "",
    ),
    (
        "Blue-Green Deployment",
        "blue-green-deployment",
        "Two identical environments: traffic switches from old (blue) to new (green) in one cutover.",
        "Instant rollback by switching traffic back to blue.",
        "Migrate DB changes compatibly so both colors can run during transition.",
        "",
    ),
    (
        "Canary Releases",
        "canary-releases",
        "Routes a small percentage of traffic to a new version while monitoring errors and latency.",
        "Automate promotion and rollback on SLO breach (steps 63–65).",
        "Canary users should represent diverse traffic shapes.",
        "",
    ),
    (
        "Rolling Deployments",
        "rolling-deployments",
        "Replaces instances gradually so the service stays up during deploy—default in Kubernetes.",
        "Set `maxUnavailable` and `maxSurge` to control blast radius.",
        "Ensure backward-compatible APIs during rollouts.",
        "",
    ),
    (
        "Rollbacks",
        "rollbacks",
        "Reverts to a known-good release when a deploy causes incidents.",
        "Keep previous container images and IaC revisions addressable.",
        "Practice rollback in game days—not first time during an outage.",
        "",
    ),
    (
        "Health Checks",
        "health-checks",
        "Endpoints or scripts that report whether an instance should receive traffic.",
        "Separate **liveness** (restart if broken) from **readiness** (member of load balancer pool).",
        "Health checks should be cheap and avoid hitting dependencies that are optional.",
        "",
    ),
    (
        "Liveness & Readiness Probes",
        "liveness-and-readiness-probes",
        "Kubernetes probes: liveness restarts the pod; readiness removes it from Service endpoints until ready.",
        "Do not point liveness at downstream DB failure— that restarts all pods uselessly.",
        "Readiness can wait for migrations or warmup caches on startup.",
        """```yaml
readinessProbe:
  httpGet:
    path: /ready
    port: 8080
  periodSeconds: 5
livenessProbe:
  httpGet:
    path: /live
    port: 8080
  periodSeconds: 10
```""",
    ),
    (
        "Monitoring",
        "monitoring",
        "Collects signals (metrics, logs, traces) so teams know system health and can detect regressions.",
        "Monitor golden signals: latency, traffic, errors, saturation (Google SRE).",
        "Dashboards answer known questions; alerts fire on user-impacting conditions.",
        "",
    ),
    (
        "Logging",
        "logging",
        "Structured records of events with correlation IDs for debugging and audit.",
        "Log in JSON with `trace_id`, level, and stable field names.",
        "Never log secrets, full PAN, or raw passwords.",
        "",
    ),
    (
        "Distributed Tracing",
        "distributed-tracing",
        "Follows one request across services with span IDs—shows where latency and errors originate.",
        "Propagate trace context (W3C `traceparent`) on every outbound call.",
        "Sample in production (e.g. 1–10%) but keep error traces.",
        "",
    ),
    (
        "Metrics",
        "metrics",
        "Numeric time-series (counters, gauges, histograms) for dashboards and alerting.",
        "Use histograms for latency—not averages alone.",
        "Label cardinality explosion (unique user IDs as labels) breaks TSDBs.",
        "",
    ),
    (
        "Alerts",
        "alerts",
        "Automated notifications when metrics or logs cross thresholds tied to user pain.",
        "Page humans only for **actionable, urgent** conditions; ticket the rest.",
        "Every alert should link to a runbook (step 110).",
        "",
    ),
    (
        "SLOs",
        "slos",
        "Service Level Objectives—target reliability or latency (e.g. 99.9% successful requests/month).",
        "SLOs should reflect user experience, not internal vanity metrics.",
        "Fewer, clearer SLOs beat dozens of unowned targets.",
        "",
    ),
    (
        "SLIs",
        "slis",
        "Service Level Indicators—measurable metrics that feed SLOs (availability, latency, freshness).",
        "Define SLI from the **user’s perspective** (successful checkout, not CPU).",
        "Measure at the load balancer or client when possible.",
        "",
    ),
    (
        "Error Budgets",
        "error-budgets",
        "Allowed unreliability derived from SLO (100% − SLO); balances feature velocity vs stability work.",
        "When budget is exhausted, freeze risky launches and focus on reliability.",
        "Error budget policy should be agreed with product, not only SRE.",
        "",
    ),
    (
        "Observability",
        "observability",
        "Ability to understand internal state from external outputs—metrics, logs, traces, and profiling.",
        "Instrument new features before launch, not after the first outage.",
        "High-cardinality debugging uses traces + structured logs together.",
        "",
    ),
    (
        "Secrets Management",
        "secrets-management",
        "Stores API keys and passwords in vaults (HashiCorp Vault, AWS Secrets Manager) with rotation and audit.",
        "Never commit secrets to git; inject at runtime via env or sidecars.",
        "Short-lived credentials beat long-lived static keys.",
        "",
    ),
    (
        "IAM",
        "iam",
        "Identity and Access Management—policies defining who can perform which actions on which resources.",
        "Least privilege: default deny, grant minimal roles per service account.",
        "Regularly audit unused permissions and cross-account trust.",
        "",
    ),
    (
        "OAuth",
        "oauth",
        "Delegated authorization framework letting users grant limited access without sharing passwords.",
        "Use authorization code flow with PKCE for public clients.",
        "Validate redirect URIs strictly; rotate client secrets.",
        "",
    ),
    (
        "JWT Rotation",
        "jwt-rotation",
        "Signing keys for JSON Web Tokens are rotated on a schedule; old keys verify until tokens expire.",
        "Publish JWKS endpoint; support `kid` header for key selection.",
        "Short access token TTL + refresh tokens reduce stolen-token impact.",
        "",
    ),
    (
        "TLS",
        "tls",
        "Encrypts data in transit and authenticates servers (and optionally clients) via certificates.",
        "TLS 1.2+ everywhere; automate cert renewal (Let’s Encrypt, ACM).",
        "Enable HSTS for browser-facing apps.",
        "",
    ),
    (
        "Encryption at Rest",
        "encryption-at-rest",
        "Protects stored data on disk via database or volume encryption (AES-256, KMS-managed keys).",
        "Encrypt backups and snapshots with separate key policies.",
        "Encryption at rest does not replace access control.",
        "",
    ),
    (
        "Encryption in Transit",
        "encryption-in-transit",
        "Protects data moving between services—TLS/mTLS between apps, not only client to edge.",
        "Use mTLS or service mesh in zero-trust internal networks.",
        "Verify certificate chains in outbound HTTP clients.",
        "",
    ),
    (
        "WAF",
        "waf",
        "Web Application Firewall filters HTTP traffic for OWASP-style attacks at the edge.",
        "Start with managed rule sets; tune false positives in log-only mode.",
        "WAF complements secure coding—it does not replace input validation.",
        "",
    ),
    (
        "DDoS Protection",
        "ddos-protection",
        "Mitigates volumetric and application-layer floods via scrubbing, rate limits, and anycast edge.",
        "Use cloud shield + CDN; have runbooks for attack spikes.",
        "Separate infra DDoS from application abuse (step 1).",
        "",
    ),
    (
        "CORS",
        "cors",
        "Cross-Origin Resource Sharing controls which browser origins may call your API with credentials.",
        "Never use `Access-Control-Allow-Origin: *` with credentials.",
        "Preflight OPTIONS must be handled consistently on all routes.",
        "",
    ),
    (
        "CSRF",
        "csrf",
        "Cross-Site Request Forgery tricks a logged-in browser into unwanted actions on your site.",
        "Use SameSite cookies, CSRF tokens for cookie-auth forms, and re-auth for sensitive actions.",
        "JWT in Authorization header is less CSRF-prone than cookie-only auth for SPAs.",
        "",
    ),
    (
        "SQL Injection",
        "sql-injection",
        "Untrusted input concatenated into SQL lets attackers read or mutate database data.",
        "Always use parameterized queries / prepared statements.",
        "ORMs help but raw SQL strings still need parameters.",
        """```python
# Bad: f-string SQL
# Good:
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```""",
    ),
    (
        "XSS",
        "xss",
        "Cross-Site Scripting injects scripts into pages viewed by other users.",
        "Context-aware encoding on output; Content-Security-Policy as defense in depth.",
        "Prefer frameworks that auto-escape templates.",
        "",
    ),
    (
        "SSRF",
        "ssrf",
        "Server-Side Request Forgery makes your server fetch attacker-chosen URLs (metadata, internal IPs).",
        "Block link-local and private IP ranges; validate URLs against allowlists.",
        "Disable unnecessary URL fetch features in webhooks and importers.",
        "",
    ),
    (
        "Database Migrations",
        "database-migrations",
        "Versioned, repeatable scripts evolve schema and data alongside application releases.",
        "Make migrations **backward compatible** for rolling deploys (expand-contract pattern).",
        "Run migrations in CI against a copy of production-like data when possible.",
        "",
    ),
    (
        "Schema Versioning",
        "schema-versioning",
        "Tracks compatible evolution of event and API payloads so producers and consumers can roll independently.",
        "Add fields as optional; avoid breaking renames without dual-write periods.",
        "Use schema registry for Avro/Protobuf in Kafka pipelines.",
        "",
    ),
    (
        "Disaster Recovery",
        "disaster-recovery",
        "Plans and tooling to restore service after region-wide or catastrophic failures.",
        "Define RTO/RPO per tier; test restores quarterly.",
        "DR is a process—backups alone are not DR (steps 84–85).",
        "",
    ),
    (
        "Backups",
        "backups",
        "Periodic snapshots of data and config stored offsite with retention policies.",
        "Encrypt backups; test **restore**, not just backup job success.",
        "Separate backup credentials from production admin.",
        "",
    ),
    (
        "Failover",
        "failover",
        "Automatic or manual switch to standby systems when primary fails.",
        "DNS and DB failover have propagation delay—document expected downtime.",
        "Run game days that actually trigger failover.",
        "",
    ),
    (
        "Multi-Region Deployment",
        "multi-region-deployment",
        "Active or standby copies of service in multiple geographic regions for latency and availability.",
        "Data replication across regions adds consistency complexity (steps 34–35).",
        "Route users with geo-DNS; keep config drift controlled via IaC (step 104).",
        "",
    ),
    (
        "Chaos Engineering",
        "chaos-engineering",
        "Intentionally injects failures in controlled experiments to validate resilience assumptions.",
        "Start with small blast radius (kill one pod) in non-prod, then prod with guardrails.",
        "Every experiment needs a hypothesis and abort conditions.",
        "",
    ),
    (
        "Cost Optimization",
        "cost-optimization",
        "Right-sizing instances, reserved capacity, storage lifecycle, and eliminating waste without harming SLOs.",
        "Tag resources by team and environment for chargeback visibility.",
        "Cheaper architecture that misses SLO is not savings.",
        "",
    ),
    (
        "Cold Starts",
        "cold-starts",
        "Latency spike when a serverless function or scaled-to-zero instance boots before handling traffic.",
        "Keep dependencies minimal; use provisioned concurrency for hot paths.",
        "Warmup traffic or smaller deployment packages reduce init time.",
        "",
    ),
    (
        "Serverless Limits",
        "serverless-limits",
        "Concurrency caps, execution timeouts, payload sizes, and VPC cold paths imposed by FaaS platforms.",
        "Design around max duration; offload long work to queues.",
        "Watch account-level concurrency limits during traffic spikes.",
        "",
    ),
    (
        "Latency",
        "latency",
        "Time for one operation to complete—dominates perceived speed for interactive apps.",
        "Optimize critical path; parallelize independent calls cautiously.",
        "Measure at percentiles, not mean (step 93).",
        "",
    ),
    (
        "Throughput",
        "throughput",
        "Work completed per unit time (requests/s, rows/s)—capacity planning metric.",
        "Load test to find knee of the curve before saturation.",
        "Throughput gains mean little if error rate or latency explodes.",
        "",
    ),
    (
        "P99 Latency",
        "p99-latency",
        "99th percentile latency—1% of requests are slower than this value.",
        "SLO on P99 aligns with tail user experience better than average.",
        "Compare P99 before and after deploys in canaries.",
        "",
    ),
    (
        "Tail Latency",
        "tail-latency",
        "Slowest requests in a distribution—often caused by GC, lock contention, or slow dependencies.",
        "Hedged requests and timeouts trim tails but can amplify load—use carefully.",
        "One slow downstream can block thread pools—bulkheads help.",
        "",
    ),
    (
        "Network Partitions",
        "network-partitions",
        "Nodes lose contact but keep running—CAP and consensus protocols decide behavior.",
        "Design split-brain prevention (quorum, fencing tokens).",
        "Retries during partitions can duplicate work—idempotency required.",
        "",
    ),
    (
        "Clock Skew",
        "clock-skew",
        "Different machines disagree on time—breaks ordering, TTL, and lease logic if ignored.",
        "Use NTP/chrony; prefer logical clocks (Lamport, vector) for ordering events.",
        "Do not use wall clock alone for distributed uniqueness.",
        "",
    ),
    (
        "DNS",
        "dns",
        "Maps hostnames to IPs with TTL-based caching—critical for failover and service discovery.",
        "Lower TTL before planned migrations; understand resolver caching.",
        "Use health-checked DNS or traffic managers for global routing.",
        "",
    ),
    (
        "TCP vs UDP",
        "tcp-vs-udp",
        "TCP gives reliable ordered delivery; UDP is lightweight and datagram-based for loss-tolerant realtime media.",
        "HTTP/3 runs over QUIC (UDP) with built-in encryption and migration.",
        "Choose UDP only when you handle loss/reorder in application logic.",
        "",
    ),
    (
        "HTTP/2 & HTTP/3",
        "http2-and-http3",
        "Multiplexed HTTP versions reducing head-of-line blocking; HTTP/3 uses QUIC over UDP.",
        "Enable HTTP/2+TLS at edge; terminate and proxy to upstreams as supported.",
        "Server push is rarely needed—prefer preload hints.",
        "",
    ),
    (
        "gRPC",
        "grpc",
        "High-performance RPC over HTTP/2 with Protobuf contracts and streaming.",
        "Great for internal service-to-service calls with strong typing.",
        "Use deadlines and metadata for auth propagation.",
        "",
    ),
    (
        "Webhooks",
        "webhooks",
        "HTTP callbacks notify external systems when events occur—inverse of polling.",
        "Sign payloads (HMAC), verify timestamps, and retry with backoff on receiver failures.",
        "Expose idempotent receiver endpoints keyed by event ID.",
        "",
    ),
    (
        "API Versioning",
        "api-versioning",
        "Strategy for evolving public APIs without breaking existing clients (URL, header, or content negotiation).",
        "Prefer additive changes; deprecate with timelines and metrics on old versions.",
        "Version at the resource contract level, not every field rename.",
        "",
    ),
    (
        "Semantic Versioning",
        "semantic-versioning",
        "MAJOR.MINOR.PATCH—breaking vs backward-compatible vs patch fixes for libraries and APIs.",
        "Bump MAJOR when breaking; document migration guides.",
        "Automate changelog from conventional commits where possible.",
        "",
    ),
    (
        "Infrastructure as Code",
        "infrastructure-as-code",
        "Defines cloud and cluster resources in versioned files reviewed like application code.",
        "Plan/apply in CI; drift detection catches manual console changes.",
        "Modules encapsulate reuse; state files are sensitive assets.",
        "",
    ),
    (
        "Terraform",
        "terraform",
        "Declarative IaC tool with plan/apply workflow and provider ecosystem for AWS, GCP, Azure, Kubernetes.",
        "Remote state with locking; separate state per environment.",
        "Use `terraform plan` in PR checks before apply.",
        """```hcl
resource "aws_s3_bucket" "logs" {
  bucket = "${var.env}-app-logs"
}
```""",
    ),
    (
        "Helm Charts",
        "helm-charts",
        "Packages Kubernetes manifests as templated releases with values per environment.",
        "Pin chart versions; test upgrades in staging with `helm diff`.",
        "Keep secrets out of values.yaml—use External Secrets or Sealed Secrets.",
        "",
    ),
    (
        "Build Caching",
        "build-caching",
        "Reuses prior compile layers, dependency downloads, and test artifacts to shorten CI time.",
        "Cache keyed by lockfiles (`package-lock.json`, `go.sum`).",
        "Invalidate cache when toolchain version changes.",
        "",
    ),
    (
        "Dependency Hell",
        "dependency-hell",
        "Conflicting transitive library versions, diamond dependencies, and unmaintained packages.",
        "Regular dependency updates beat big-bang upgrades; use SBOM and scanners.",
        "Vendor or pin where supply-chain risk is high.",
        "",
    ),
    (
        "Production Incidents",
        "production-incidents",
        "Unplanned events degrading or interrupting service—require coordinated response and communication.",
        "Establish incident commander role and a single customer-facing status channel.",
        "Fix mitigations first, root cause second when users are still impacted.",
        "",
    ),
    (
        "On-Call",
        "on-call",
        "Rotation of engineers responsible for responding to pages outside business hours.",
        "Runbooks and dashboards reduce mean time to mitigate.",
        "Track toil from repeated pages—automate or fix root causes.",
        "",
    ),
    (
        "Postmortems",
        "postmortems",
        "Blameless write-ups after incidents capturing timeline, impact, root cause, and action items.",
        "Focus on systems and process, not individuals.",
        "Close action items with owners and dates—or the postmortem is theater.",
        "",
    ),
]

assert len(TOPICS) == 111, len(TOPICS)


def slug_file(n: int, slug: str) -> str:
    return f"{n:02d}-{slug}.md"


def nav(n: int) -> str:
    prev_link = ""
    next_link = ""
    if n > 1:
        prev_slug = TOPICS[n - 2][1]
        prev_link = f"[← Prev]({slug_file(n - 1, prev_slug)}) | "
    if n < 111:
        next_slug = TOPICS[n][1]
        next_link = f" | [Next →]({slug_file(n + 1, next_slug)})"
    return f"\n---\n\n{prev_link}[Index](index.md){next_link}\n"


def render_step(n: int, topic: tuple[str, str, str, str, str, str]) -> str:
    title, slug, desc, key, tip, extra = topic
    body = f"# Step {n}. {title}\n\n"
    body += f"{desc}\n\n"
    body += "## Why it matters\n\n"
    body += f"- Operators and backend engineers encounter **{title.lower()}** when scaling services, shipping safely, or responding to outages.\n"
    body += f"- Pair this topic with neighboring steps in the index for end-to-end context.\n\n"
    if extra.strip():
        body += extra.strip() + "\n\n"
    body += f"## Key point\n\n{key}\n\n"
    body += f"## Tip\n\n{tip}\n"
    body += nav(n)
    return body


def render_index() -> str:
    lines = [
        "# Backend & production engineering — 111 topics",
        "",
        "Formacio study document",
        "",
        "Structured from the **@nataindata** backend engineering carousel (topics 1–111): traffic control through postmortems. Each step has a short description, **key point**, **tip**, and code or diagrams where they clarify the idea. Text and Mermaid only — no image assets.",
        "",
        "## How to use this course",
        "",
        "- Work sequentially for a full curriculum, or jump by part below.",
        "- Complements [Backend architecture patterns](../backend-architecture-patterns/index.md) (monolith, microservices, CQRS) with day-to-day production mechanics.",
        "- Pair security steps (67–80) with [Cybersecurity notes](../cybersecurity-notes/index.md) for deeper OWASP coverage.",
        "",
        "## Curriculum map",
        "",
        "```mermaid",
        "flowchart TB",
        "  P1[Part 1: Traffic & resilience] --> P2[Part 2: Data & consistency]",
        "  P2 --> P3[Part 3: Scale & releases]",
        "  P3 --> P4[Part 4: Observability & security]",
        "  P4 --> P5[Part 5: DR & networking]",
        "  P5 --> P6[Part 6: IaC & incidents]",
        "```",
        "",
    ]
    for part_title, part_desc, start, end in PARTS:
        lines.append(f"### {part_title} (steps {start}–{end})")
        lines.append("")
        lines.append(part_desc)
        lines.append("")
        lines.append("| Step | Topic | Description |")
        lines.append("|------|--------|-------------|")
        for i in range(start, end + 1):
            title, slug, desc, _, _, _ = TOPICS[i - 1]
            short = desc if len(desc) <= 120 else desc[:117] + "..."
            lines.append(
                f"| {i} | [{title}]({slug_file(i, slug)}) | {short} |"
            )
        lines.append("")
    lines.append("Browse any step for the key point, tip, and examples.")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.md").write_text(render_index(), encoding="utf-8")
    for i, topic in enumerate(TOPICS, start=1):
        path = OUT / slug_file(i, topic[1])
        path.write_text(render_step(i, topic), encoding="utf-8")
    print(f"Wrote {len(TOPICS) + 1} files to {OUT}")


if __name__ == "__main__":
    main()
