# Step 9. Executors and Thread Pools

## 1. Why Thread Pools?

- **Reuse** worker threads — avoid costly thread creation per task.
- **Limit** concurrency — cap active threads.
- **Queue** and manage tasks centrally.
- **Shutdown** cleanly — release resources.

## 2. Core Architecture

```mermaid
flowchart LR
    T[Tasks] --> Q[ExecutorService queue]
    Q --> W1[Worker 1]
    Q --> W2[Worker 2]
    Q --> W3[Worker 3]
    W1 & W2 & W3 --> R[Results]
```

## 3. Create and Submit

```java
import java.util.concurrent.*;

ExecutorService pool = Executors.newFixedThreadPool(3);
pool.submit(() -> System.out.println("Task"));
pool.shutdown();
```

## 4. Common Factories

| Factory | Description |
| :--- | :--- |
| `newFixedThreadPool(n)` | Fixed number of workers. |
| `newSingleThreadExecutor()` | One worker; tasks run in order. |
| `newCachedThreadPool()` | Pool grows as needed. |
| `newScheduledThreadPool(n)` | Delayed or periodic tasks. |

## 5. Scheduled Task

```java
ScheduledExecutorService scheduler = Executors.newScheduledThreadPool(1);
Runnable task = () -> System.out.println("Scheduled task");
scheduler.schedule(task, 2, TimeUnit.SECONDS);
scheduler.shutdown();
```

## 6. Shutdown

| Method | Behavior |
| :--- | :--- |
| `shutdown()` | Stop accepting new tasks; finish queued work. |
| `shutdownNow()` | Try to interrupt workers; return pending tasks. |
| `awaitTermination(timeout, unit)` | Block until pool finishes or timeout. |

## Takeaway

Submit tasks to executors; do not create unlimited raw threads.

---

[Index](index.md) | [← Prev](08-volatile-and-atomic-variables.md) | [Next →](10-callable-future-and-completablefuture.md)
