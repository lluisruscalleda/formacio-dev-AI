# Java multithreading & exceptions — 18 steps

Formacio study document · Carousel: **Java multithreading & exceptions**

Threads, synchronization, executors, and concurrent collections — then Java exception hierarchy, handling, propagation, try-with-resources, and production practices. Steps link in order with text diagrams only (no image assets).

## Learning path

```mermaid
flowchart LR
  subgraph MT[Multithreading 1–12]
    S1[1 Fundamentals] --> S2[2 States]
    S2 --> S3[3 Creating threads]
    S3 --> S4[4 Control]
    S4 --> S5[5 Races]
    S5 --> S6[6 Locks]
    S6 --> S7[7 wait/notify]
    S7 --> S8[8 volatile/atomic]
    S8 --> S9[9 Executors]
    S9 --> S10[10 Future/CF]
    S10 --> S11[11 Collections]
    S11 --> S12[12 Best practices]
  end
  subgraph EX[Exceptions 13–18]
    S13[13 Hierarchy] --> S14[14 try/catch]
    S14 --> S15[15 throw/throws]
    S15 --> S16[16 Propagation]
    S16 --> S17[17 TWR]
    S17 --> S18[18 Review]
  end
  S12 --> S13
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [Multithreading fundamentals](01-multithreading-fundamentals.md) | Threads vs processes, concurrency vs parallelism, shared heap model. |
| 2 | [Thread lifecycle and states](02-thread-lifecycle-and-states.md) | NEW through TERMINATED, transitions, `getState()`, start-once rule. |
| 3 | [Creating threads in Java](03-creating-threads-in-java.md) | Extend `Thread`, `Runnable`, lambdas, `start()` vs `run()`. |
| 4 | [Thread control methods](04-thread-control-methods.md) | `sleep`, `join`, `interrupt`, priority hints, daemon threads. |
| 5 | [Shared data and race conditions](05-shared-data-and-race-conditions.md) | Mutable shared state, lost updates, visibility vs atomicity. |
| 6 | [Synchronization and locks](06-synchronization-and-locks.md) | `synchronized`, monitors, `ReentrantLock`, rules for critical sections. |
| 7 | [Inter-thread communication](07-inter-thread-communication.md) | `wait`, `notify`, `notifyAll`, while-loop condition pattern. |
| 8 | [Volatile and atomic variables](08-volatile-and-atomic-variables.md) | Visibility flags, `AtomicInteger`, CAS, when to use locks. |
| 9 | [Executors and thread pools](09-executors-and-thread-pools.md) | `ExecutorService`, pool types, scheduling, shutdown. |
| 10 | [Callable, Future, and CompletableFuture](10-callable-future-and-completablefuture.md) | Tasks with results, async pipelines, combining stages. |
| 11 | [Concurrent collections](11-concurrent-collections.md) | `ConcurrentHashMap`, blocking queues, atomic map APIs. |
| 12 | [Concurrency problems and best practices](12-concurrency-problems-and-best-practices.md) | Deadlock, starvation, safe design, interruption checklist. |
| 13 | [Exception fundamentals and hierarchy](13-exception-fundamentals-and-hierarchy.md) | `Throwable`, checked vs unchecked, common exception types. |
| 14 | [Try, catch, and finally](14-try-catch-and-finally.md) | Structure, multi-catch, cleanup, common mistakes. |
| 15 | [Throw, throws, and custom exceptions](15-throw-throws-and-custom-exceptions.md) | Declaring vs throwing, custom checked exceptions. |
| 16 | [Exception propagation and chaining](16-exception-propagation-and-chaining.md) | Call-stack propagation, wrapping with cause, useful APIs. |
| 17 | [Try-with-resources](17-try-with-resources.md) | `AutoCloseable`, multiple resources, close order. |
| 18 | [Exception best practices and quick review](18-exception-best-practices-and-quick-review.md) | Specific catches, interruption, logging, quick reference table. |
