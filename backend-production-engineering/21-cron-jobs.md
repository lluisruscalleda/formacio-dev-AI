# Step 21. Cron Jobs

Schedules recurring tasks (reports, cleanups, sync jobs) at fixed times or intervals.

## Why it matters

- Operators and backend engineers encounter **cron jobs** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Run cron in Kubernetes as CronJob with concurrency policy `Forbid` when overlap is dangerous.

## Tip

Use distributed locks if multiple schedulers could fire the same job (step 38).

---

[← Prev](20-dead-letter-queues.md) | [Index](index.md) | [Next →](22-websockets.md)
