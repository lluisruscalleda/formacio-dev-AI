# Tests / audits / monitoring cases

Formacio **case** collection — not step-by-step courses.

Each entry is a short, real-world story: a symptom showed up in production or staging, someone measured or audited it, and a targeted fix followed. Use these when you want **judgment and tradeoffs** (where to look first, what *not* to rewrite, how to validate the win) rather than a syllabus of concepts.

## How cases differ from courses

| | **Courses** (other topic folders) | **Cases** (this folder) |
|---|-----------------------------------|-------------------------|
| Shape | Numbered steps, breadth | One incident or audit narrative |
| Goal | Learn a topic end to end | See how diagnosis and scope discipline play out |
| Output | Key points + tips per step | Context → signal → decision → result → lesson |

## Case index

| Case | Title | Description |
|------|--------|-------------|
| 01 | [Same page, same DB: 45s analytics with EF → 2s with Dapper](01-same-page-ef-analytics-to-dapper.md) | Booking-platform analytics choked on large filtered aggregates in Entity Framework; only the heavy read path moved to hand-written SQL via Dapper. |
| 02 | [200 OK but broken: silent Python in FastAPI](02-fastapi-200-ok-silent-python-bugs.md) | Missing `()`, missing `return`, and eager `datetime.now()`—API green while commits, 404s, and conditionals never ran. |
| 03 | [Slower every month: too many reads, not too few servers](03-slower-app-too-many-db-reads.md) | Multi-tenant lists degraded with data volume; audit found scan-heavy queries and indexes—scale would not fix it. |

Browse a case for the full write-up, code contrast, and discussion prompts.
