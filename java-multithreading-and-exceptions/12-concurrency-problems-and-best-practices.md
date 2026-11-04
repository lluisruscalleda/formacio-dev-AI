# Step 12. Concurrency Problems and Best Practices

## 1. Deadlock

Two or more threads wait forever for locks held by each other.

```mermaid
flowchart LR
    TA[Thread A holds Lock 1]
    TB[Thread B holds Lock 2]
    TA -->|waits for Lock 2| TB
    TB -->|waits for Lock 1| TA
```

## 2. Avoid Deadlock

- Acquire locks in one **fixed global order**.
- Minimize nested locking.
- Use `tryLock(timeout)` when appropriate.
- Never call slow external work while holding a lock.

## 3. Other Problems

| Problem | Description |
| :--- | :--- |
| **Starvation** | Thread rarely gets CPU or lock. |
| **Livelock** | Threads react but make no progress. |
| **Data race** | Unsynchronized conflicting memory access. |
| **Thread leak** | Threads or executors never shut down. |

## 4. Safe Design

- Prefer **immutable** objects.
- Minimize **shared state**.
- Use **thread confinement**.
- Use **executors** and **concurrent collections**.

## 5. Reliable Task Pattern

```java
try {
    // task work
} catch (InterruptedException e) {
    Thread.currentThread().interrupt();
} finally {
    // release resources
}
```

## 6. Review Checklist

- Shared state identified?
- Correct lock?
- Critical section small?
- Executor shut down?
- Interruption preserved?

## Takeaway

Correctness first: minimize sharing and define clear ownership.

---

[Index](index.md) | [← Prev](11-concurrent-collections.md) | [Next →](13-exception-fundamentals-and-hierarchy.md)
