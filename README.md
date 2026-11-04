# Formacio study topics

Markdown guides derived from shared training carousels: step-by-step topics with key points, examples, and exam tips.

## Tests / audits / monitoring cases

Short **case** write-ups (not numbered courses): real symptoms, scoped fixes, and lessons. Start at the [cases index](tests-audits-monitoring-cases/index.md).

| Case | Start here | Description |
|------|------------|-------------|
| [01 — EF analytics 45s → Dapper 2s](tests-audits-monitoring-cases/01-same-page-ef-analytics-to-dapper.md) | Performance audit on a booking platform: keep EF for CRUD, raw SQL only for heavy analytics. |
| [02 — 200 OK, logic silent](tests-audits-monitoring-cases/02-fastapi-200-ok-silent-python-bugs.md) | FastAPI + SQLAlchemy: `commit`/`return`/`.first()`/defaults that fail without exceptions. |
| [03 — Diagnose before scale](tests-audits-monitoring-cases/03-slower-app-too-many-db-reads.md) | Progressive slowness: excessive DB reads, plans, and indexes—not missing CPU. |

## Courses

| Topic | Start here | Description |
|-------|------------|-------------|
| [Kafka data pipeline (15 steps)](kafka-pipeline/index.md) | End-to-end streaming analytics: sources → Kafka → PySpark → SQL → warehouse. |
| [LLM architecture (15 steps)](llm-architecture/index.md) | Decoder Transformer stack: tokenization through pretraining, alignment, and inference. |
| [Agentic AI project (9 steps)](agentic-ai-project/index.md) | End-to-end agent: config, RAG, planner, tools, memory, API, tests. |
| [RAG pipeline for beginners (20 steps)](rag-pipeline-beginners/index.md) | Index documents, retrieve with embeddings, prompt the LLM, evaluate and ship. |
| [Vector database handbook (18 steps)](vector-database-handbook/index.md) | Embeddings, similarity search, Qdrant local mini project, filters, and RAG hook-up. |
| [AI agents for developers (18 steps)](ai-agents-for-developers/index.md) | Agent fundamentals, tools, RAG, workflows, guardrails, coding agents, and production checklist. |
| [Cybersecurity notes (15 steps)](cybersecurity-notes/index.md) | CIA triad, threats and attacks, network/web security, crypto, OWASP, and secure coding. |
| [Backend architecture patterns (7 steps)](backend-architecture-patterns/index.md) | Monolith, microservices, event-driven, serverless, layered, hexagonal, and CQRS — with diagrams and tradeoffs. |
| [Backend & production engineering (111 topics)](backend-production-engineering/index.md) | Rate limiting through postmortems — resilience, data, deploys, observability, security, DR, networking, IaC, and incidents. |
| [Python handbook (15 steps)](python-handbook/index.md) | Basics through collections, files, exceptions, modules, packages, and virtual environments. |
| [GraphQL notes (16 steps)](graphql-notes/index.md) | Schema SDL, queries, mutations, resolvers, N+1/DataLoader, pagination, errors, security, subscriptions, production. |
| [Beginner agentic AI projects (6 steps)](beginner-agentic-ai-projects/index.md) | Five small Python agents: tool calling, RAG, planning, human approval, bug triage. |
| [Java multithreading & exceptions (18 steps)](java-multithreading-and-exceptions/index.md) | Threads, locks, executors, concurrent collections, and Java exception handling end to end. |
| [AWS S3 complete notes (18 steps)](aws-s3-complete-notes/index.md) | Buckets, security, storage classes, lifecycle, replication, events, monitoring, CLI/SDK, and production design. |
| [RAG architectures (5 steps)](rag-architectures/index.md) | Basic → advanced → hybrid → graph → agentic RAG: pipelines, RRF, knowledge graphs, and tool-using agents. |
| [Big Data Analytics Part 2 (13 steps)](big-data-analytics-part-2/index.md) | Spark, Kafka, Flink, lakehouse patterns, ETL/ELT, cloud stacks, security, and real-time architecture. |
| [Beginner Python projects — real skills (6 steps)](beginner-python-projects-real-skills/index.md) | Five hands-on CLI projects: file organizer, QR codes, typing test, PDF toolkit, website change tracker. |
| [Playwright API automation (6 steps)](playwright-api-automation/index.md) | API testing with Playwright: HTTP methods, auth, assertions, framework layout, and SDET study roadmap. |
| [Top 30 ReactJS interview questions (6 steps)](top-30-reactjs-interview-questions/index.md) | Effects, Hooks, reconciliation, render/commit, performance, lazy loading, RSC, and hydration—Q&A from slides. |

Browse any topic index for the full table of contents and step-by-step guides.
