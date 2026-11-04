# Backend & production engineering — 111 topics

Formacio study document

Structured from the **@nataindata** backend engineering carousel (topics 1–111): traffic control through postmortems. Each step has a short description, **key point**, **tip**, and code or diagrams where they clarify the idea. Text and Mermaid only — no image assets.

## How to use this course

- Work sequentially for a full curriculum, or jump by part below.
- Complements [Backend architecture patterns](../backend-architecture-patterns/index.md) (monolith, microservices, CQRS) with day-to-day production mechanics.
- Pair security steps (67–80) with [Cybersecurity notes](../cybersecurity-notes/index.md) for deeper OWASP coverage.

## Curriculum map

```mermaid
flowchart TB
  P1[Part 1: Traffic & resilience] --> P2[Part 2: Data & consistency]
  P2 --> P3[Part 3: Scale & releases]
  P3 --> P4[Part 4: Observability & security]
  P4 --> P5[Part 5: DR & networking]
  P5 --> P6[Part 6: IaC & incidents]
```

### Traffic, platforms & resilience (steps 1–19)

Core patterns for handling load, deploying software, and surviving failures.

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Rate Limiting](01-rate-limiting.md) | Controls how many requests a client or tenant may send in a time window so abusive or accidental traffic cannot overw... |
| 2 | [Caching](02-caching.md) | Stores frequently read data closer to the consumer (in-process, Redis, or CDN) to cut latency and database load. |
| 3 | [Load Balancing](03-load-balancing.md) | Distributes incoming requests across multiple healthy backend instances so no single server bears all traffic. |
| 4 | [Reverse Proxies](04-reverse-proxies.md) | A server that terminates client connections and forwards requests to upstream apps—often adding TLS, compression, and... |
| 5 | [API Gateways](05-api-gateways.md) | Single entry point for clients that handles routing, auth, throttling, request transformation, and sometimes aggregat... |
| 6 | [CI/CD](06-ci-cd.md) | Continuous integration builds and tests every change; continuous delivery/deployment automates promotion to productio... |
| 7 | [Docker](07-docker.md) | Packages an application and its dependencies into immutable images run as isolated containers on shared hosts. |
| 8 | [Kubernetes](08-kubernetes.md) | Orchestrates containers across a cluster: scheduling, scaling, networking, secrets, and rolling updates. |
| 9 | [Service Discovery](09-service-discovery.md) | Lets services find each other by logical name instead of hard-coded IPs as instances scale up and down. |
| 10 | [Circuit Breakers](10-circuit-breakers.md) | Stops calling a failing dependency after a threshold, giving it time to recover and protecting your own latency and t... |
| 11 | [Timeouts](11-timeouts.md) | Upper bound on how long a caller waits for an operation; prevents hung requests from tying up resources indefinitely. |
| 12 | [Retries](12-retries.md) | Re-attempts failed operations when failures may be transient (network blip, 503 from overloaded peer). |
| 13 | [Exponential Backoff](13-exponential-backoff.md) | Increases delay between retries exponentially (often with jitter) so recovering systems are not hammered. |
| 14 | [Idempotency](14-idempotency.md) | Repeating the same request produces the same result—critical for safe retries and duplicate delivery from queues. |
| 15 | [Message Queues](15-message-queues.md) | Buffers work between producers and consumers so systems can decouple, absorb spikes, and process asynchronously. |
| 16 | [Pub/Sub](16-pub-sub.md) | Publishers emit events to a topic; many subscribers receive copies without knowing each other. |
| 17 | [Event-Driven Architecture](17-event-driven-architecture.md) | Services communicate by publishing and reacting to events instead of synchronous chains of RPC calls. |
| 18 | [Distributed Transactions](18-distributed-transactions.md) | Attempts to keep data consistent across multiple services or databases in one atomic unit—hard at scale. |
| 19 | [Saga Pattern](19-saga-pattern.md) | Coordinates a long-running business process with local transactions and compensating actions if a step fails. |

### Messaging, data & distributed consistency (steps 20–41)

Queues, realtime APIs, database scaling, and concurrency in distributed systems.

| Step | Topic | Description |
|------|--------|-------------|
| 20 | [Dead Letter Queues](20-dead-letter-queues.md) | Holds messages that failed processing after max retries so operators can inspect, fix, and replay safely. |
| 21 | [Cron Jobs](21-cron-jobs.md) | Schedules recurring tasks (reports, cleanups, sync jobs) at fixed times or intervals. |
| 22 | [WebSockets](22-websockets.md) | Full-duplex persistent connection between client and server for low-latency push and interactive apps. |
| 23 | [Long Polling](23-long-polling.md) | Client requests data; server holds the connection open until new data exists or a timeout occurs. |
| 24 | [Server-Sent Events](24-server-sent-events.md) | One-way HTTP stream from server to browser using `text/event-stream`—lighter than WebSockets for feeds. |
| 25 | [Database Indexing](25-database-indexing.md) | Data structures (B-tree, hash, GIN, etc.) that speed up lookups at the cost of write overhead and storage. |
| 26 | [Query Optimization](26-query-optimization.md) | Tuning SQL and ORM queries to minimize rows scanned, sort cost, and round trips. |
| 27 | [N+1 Queries](27-n-plus-one-queries.md) | One query loads a list, then N additional queries load related rows—classic ORM performance trap. |
| 28 | [Connection Pooling](28-connection-pooling.md) | Reuses a bounded set of DB connections instead of opening a new TCP session per request. |
| 29 | [Read Replicas](29-read-replicas.md) | Copies of primary data serve read traffic while writes go to the leader. |
| 30 | [Sharding](30-sharding.md) | Splits data across multiple databases by a shard key so each node holds a subset of rows. |
| 31 | [Partitioning](31-partitioning.md) | Divides one logical table into physical segments (by range, hash, or list) inside one database cluster. |
| 32 | [Replication](32-replication.md) | Copies data from a primary to one or more replicas for availability, read scale, or DR. |
| 33 | [Leader Election](33-leader-election.md) | Ensures one node in a cluster acts as coordinator for writes or scheduled work at a time. |
| 34 | [CAP Theorem](34-cap-theorem.md) | During a network partition, a distributed system must choose between strong consistency (C) and availability (A) for ... |
| 35 | [Eventual Consistency](35-eventual-consistency.md) | Replicas converge to the same state over time without guaranteeing immediate reads see the latest write. |
| 36 | [Optimistic Locking](36-optimistic-locking.md) | Assumes conflicts are rare: read version, update only if version unchanged at commit time. |
| 37 | [Pessimistic Locking](37-pessimistic-locking.md) | Locks rows or resources up front (`SELECT FOR UPDATE`) to prevent concurrent conflicting writes. |
| 38 | [Distributed Locks](38-distributed-locks.md) | Mutual exclusion across processes using Redis Redlock, DynamoDB conditional writes, or etcd leases. |
| 39 | [Race Conditions](39-race-conditions.md) | Outcome depends on unpredictable ordering of concurrent operations—often bugs in counters and check-then-act logic. |
| 40 | [Deadlocks](40-deadlocks.md) | Two or more transactions wait on each other’s locks forever unless the DB detects and aborts one. |
| 41 | [Memory Leaks](41-memory-leaks.md) | Process memory grows because objects are retained unintentionally (listeners, caches, globals). |

### Runtime, scale, cache & release (steps 42–59)

Memory, scaling strategies, CDNs, feature flags, and safe deployments.

| Step | Topic | Description |
|------|--------|-------------|
| 42 | [Garbage Collection](42-garbage-collection.md) | Runtime reclaims unused memory automatically (JVM, Go, .NET)—tuning affects latency pauses. |
| 43 | [Thread Safety](43-thread-safety.md) | Code behaves correctly when multiple threads access shared mutable state concurrently. |
| 44 | [Backpressure](44-backpressure.md) | Slows producers when consumers cannot keep up—prevents unbounded queues from exhausting memory. |
| 45 | [Autoscaling](45-autoscaling.md) | Automatically adds or removes instances based on CPU, memory, queue depth, or custom metrics. |
| 46 | [Horizontal Scaling](46-horizontal-scaling.md) | Adds more machines or pods to handle load—requires stateless app tier or externalized session state. |
| 47 | [Vertical Scaling](47-vertical-scaling.md) | Increases CPU/RAM on a single node—simple but hits hardware ceilings. |
| 48 | [CDN](48-cdn.md) | Geographically distributed edge caches serve static and cacheable dynamic content closer to users. |
| 49 | [Edge Caching](49-edge-caching.md) | Stores responses at PoPs near users—subset of CDN strategy for HTML fragments and API GETs. |
| 50 | [Cache Invalidation](50-cache-invalidation.md) | Removing or updating stale cached entries when underlying data changes—famously hard to get right. |
| 51 | [Feature Flags](51-feature-flags.md) | Toggle behavior at runtime without redeploying—enables gradual rollout and kill switches. |
| 52 | [Blue-Green Deployment](52-blue-green-deployment.md) | Two identical environments: traffic switches from old (blue) to new (green) in one cutover. |
| 53 | [Canary Releases](53-canary-releases.md) | Routes a small percentage of traffic to a new version while monitoring errors and latency. |
| 54 | [Rolling Deployments](54-rolling-deployments.md) | Replaces instances gradually so the service stays up during deploy—default in Kubernetes. |
| 55 | [Rollbacks](55-rollbacks.md) | Reverts to a known-good release when a deploy causes incidents. |
| 56 | [Health Checks](56-health-checks.md) | Endpoints or scripts that report whether an instance should receive traffic. |
| 57 | [Liveness & Readiness Probes](57-liveness-and-readiness-probes.md) | Kubernetes probes: liveness restarts the pod; readiness removes it from Service endpoints until ready. |
| 58 | [Monitoring](58-monitoring.md) | Collects signals (metrics, logs, traces) so teams know system health and can detect regressions. |
| 59 | [Logging](59-logging.md) | Structured records of events with correlation IDs for debugging and audit. |

### Observability, security & schema evolution (steps 60–82)

SRE signals, identity and app security, and controlled database change.

| Step | Topic | Description |
|------|--------|-------------|
| 60 | [Distributed Tracing](60-distributed-tracing.md) | Follows one request across services with span IDs—shows where latency and errors originate. |
| 61 | [Metrics](61-metrics.md) | Numeric time-series (counters, gauges, histograms) for dashboards and alerting. |
| 62 | [Alerts](62-alerts.md) | Automated notifications when metrics or logs cross thresholds tied to user pain. |
| 63 | [SLOs](63-slos.md) | Service Level Objectives—target reliability or latency (e.g. 99.9% successful requests/month). |
| 64 | [SLIs](64-slis.md) | Service Level Indicators—measurable metrics that feed SLOs (availability, latency, freshness). |
| 65 | [Error Budgets](65-error-budgets.md) | Allowed unreliability derived from SLO (100% − SLO); balances feature velocity vs stability work. |
| 66 | [Observability](66-observability.md) | Ability to understand internal state from external outputs—metrics, logs, traces, and profiling. |
| 67 | [Secrets Management](67-secrets-management.md) | Stores API keys and passwords in vaults (HashiCorp Vault, AWS Secrets Manager) with rotation and audit. |
| 68 | [IAM](68-iam.md) | Identity and Access Management—policies defining who can perform which actions on which resources. |
| 69 | [OAuth](69-oauth.md) | Delegated authorization framework letting users grant limited access without sharing passwords. |
| 70 | [JWT Rotation](70-jwt-rotation.md) | Signing keys for JSON Web Tokens are rotated on a schedule; old keys verify until tokens expire. |
| 71 | [TLS](71-tls.md) | Encrypts data in transit and authenticates servers (and optionally clients) via certificates. |
| 72 | [Encryption at Rest](72-encryption-at-rest.md) | Protects stored data on disk via database or volume encryption (AES-256, KMS-managed keys). |
| 73 | [Encryption in Transit](73-encryption-in-transit.md) | Protects data moving between services—TLS/mTLS between apps, not only client to edge. |
| 74 | [WAF](74-waf.md) | Web Application Firewall filters HTTP traffic for OWASP-style attacks at the edge. |
| 75 | [DDoS Protection](75-ddos-protection.md) | Mitigates volumetric and application-layer floods via scrubbing, rate limits, and anycast edge. |
| 76 | [CORS](76-cors.md) | Cross-Origin Resource Sharing controls which browser origins may call your API with credentials. |
| 77 | [CSRF](77-csrf.md) | Cross-Site Request Forgery tricks a logged-in browser into unwanted actions on your site. |
| 78 | [SQL Injection](78-sql-injection.md) | Untrusted input concatenated into SQL lets attackers read or mutate database data. |
| 79 | [XSS](79-xss.md) | Cross-Site Scripting injects scripts into pages viewed by other users. |
| 80 | [SSRF](80-ssrf.md) | Server-Side Request Forgery makes your server fetch attacker-chosen URLs (metadata, internal IPs). |
| 81 | [Database Migrations](81-database-migrations.md) | Versioned, repeatable scripts evolve schema and data alongside application releases. |
| 82 | [Schema Versioning](82-schema-versioning.md) | Tracks compatible evolution of event and API payloads so producers and consumers can roll independently. |

### Reliability, performance & networking (steps 83–101)

DR, cost, serverless tradeoffs, latency, and protocol choices.

| Step | Topic | Description |
|------|--------|-------------|
| 83 | [Disaster Recovery](83-disaster-recovery.md) | Plans and tooling to restore service after region-wide or catastrophic failures. |
| 84 | [Backups](84-backups.md) | Periodic snapshots of data and config stored offsite with retention policies. |
| 85 | [Failover](85-failover.md) | Automatic or manual switch to standby systems when primary fails. |
| 86 | [Multi-Region Deployment](86-multi-region-deployment.md) | Active or standby copies of service in multiple geographic regions for latency and availability. |
| 87 | [Chaos Engineering](87-chaos-engineering.md) | Intentionally injects failures in controlled experiments to validate resilience assumptions. |
| 88 | [Cost Optimization](88-cost-optimization.md) | Right-sizing instances, reserved capacity, storage lifecycle, and eliminating waste without harming SLOs. |
| 89 | [Cold Starts](89-cold-starts.md) | Latency spike when a serverless function or scaled-to-zero instance boots before handling traffic. |
| 90 | [Serverless Limits](90-serverless-limits.md) | Concurrency caps, execution timeouts, payload sizes, and VPC cold paths imposed by FaaS platforms. |
| 91 | [Latency](91-latency.md) | Time for one operation to complete—dominates perceived speed for interactive apps. |
| 92 | [Throughput](92-throughput.md) | Work completed per unit time (requests/s, rows/s)—capacity planning metric. |
| 93 | [P99 Latency](93-p99-latency.md) | 99th percentile latency—1% of requests are slower than this value. |
| 94 | [Tail Latency](94-tail-latency.md) | Slowest requests in a distribution—often caused by GC, lock contention, or slow dependencies. |
| 95 | [Network Partitions](95-network-partitions.md) | Nodes lose contact but keep running—CAP and consensus protocols decide behavior. |
| 96 | [Clock Skew](96-clock-skew.md) | Different machines disagree on time—breaks ordering, TTL, and lease logic if ignored. |
| 97 | [DNS](97-dns.md) | Maps hostnames to IPs with TTL-based caching—critical for failover and service discovery. |
| 98 | [TCP vs UDP](98-tcp-vs-udp.md) | TCP gives reliable ordered delivery; UDP is lightweight and datagram-based for loss-tolerant realtime media. |
| 99 | [HTTP/2 & HTTP/3](99-http2-and-http3.md) | Multiplexed HTTP versions reducing head-of-line blocking; HTTP/3 uses QUIC over UDP. |
| 100 | [gRPC](100-grpc.md) | High-performance RPC over HTTP/2 with Protobuf contracts and streaming. |
| 101 | [Webhooks](101-webhooks.md) | HTTP callbacks notify external systems when events occur—inverse of polling. |

### Versioning, IaC & incident response (steps 102–111)

API and semver discipline, Terraform/Helm, build hygiene, and operating production.

| Step | Topic | Description |
|------|--------|-------------|
| 102 | [API Versioning](102-api-versioning.md) | Strategy for evolving public APIs without breaking existing clients (URL, header, or content negotiation). |
| 103 | [Semantic Versioning](103-semantic-versioning.md) | MAJOR.MINOR.PATCH—breaking vs backward-compatible vs patch fixes for libraries and APIs. |
| 104 | [Infrastructure as Code](104-infrastructure-as-code.md) | Defines cloud and cluster resources in versioned files reviewed like application code. |
| 105 | [Terraform](105-terraform.md) | Declarative IaC tool with plan/apply workflow and provider ecosystem for AWS, GCP, Azure, Kubernetes. |
| 106 | [Helm Charts](106-helm-charts.md) | Packages Kubernetes manifests as templated releases with values per environment. |
| 107 | [Build Caching](107-build-caching.md) | Reuses prior compile layers, dependency downloads, and test artifacts to shorten CI time. |
| 108 | [Dependency Hell](108-dependency-hell.md) | Conflicting transitive library versions, diamond dependencies, and unmaintained packages. |
| 109 | [Production Incidents](109-production-incidents.md) | Unplanned events degrading or interrupting service—require coordinated response and communication. |
| 110 | [On-Call](110-on-call.md) | Rotation of engineers responsible for responding to pages outside business hours. |
| 111 | [Postmortems](111-postmortems.md) | Blameless write-ups after incidents capturing timeline, impact, root cause, and action items. |

Browse any step for the key point, tip, and examples.
