# Step 8. Volatile and Atomic Variables

## 1. `volatile` Keyword

- Guarantees **visibility** of the latest write across threads.
- Prevents certain instruction reorderings around reads/writes.
- Does **not** make compound operations atomic.

```java
private volatile boolean running = true;
```

## 2. Good Use Case — Stop Flag

```java
private volatile boolean running = true;

public void run() {
    while (running) {
        // work
    }
}

public void stop() {
    running = false;
}
```

## 3. Important Warning

```java
volatile int count;
count++; // still unsafe — read, modify, write
```

## 4. `AtomicInteger`

```java
import java.util.concurrent.atomic.AtomicInteger;

AtomicInteger count = new AtomicInteger(0);
count.incrementAndGet();
int value = count.get();
```

## 5. Useful Atomic Methods

| Method | Description |
| :--- | :--- |
| `getAndIncrement()` | Returns current, then increments. |
| `incrementAndGet()` | Increments, returns updated value. |
| `addAndGet(n)` | Adds `n`, returns updated value. |
| `compareAndSet(expected, update)` | Sets if current equals `expected`. |

## 6. Compare-And-Set (CAS)

```mermaid
flowchart LR
    R[Read current] --> C{Equals expected?}
    C -->|yes| U[Update to new value]
    C -->|no| Retry[Retry]
    Retry --> R
```

## 7. When to Choose

| Scenario | Use |
| :--- | :--- |
| Visibility flag (e.g. `running`) | `volatile` |
| Single-variable atomic counter | `AtomicInteger` / atomics |
| Multi-step shared invariant | `synchronized` or `Lock` |

## Takeaway

`volatile` gives visibility; atomic classes give atomic updates.

---

[Index](index.md) | [← Prev](07-inter-thread-communication.md) | [Next →](09-executors-and-thread-pools.md)
