# Step 6. Synchronization and Locks

## 1. `synchronized` Method

```java
class Counter {
    private int count;
    public synchronized void increment() {
        count++;
    }
}
```

## 2. `synchronized` Block

```java
synchronized (lock) {
    balance -= amount;
}
```

Only one thread can hold the same **monitor** at a time.

## 3. Instance vs Class Lock

| Scenario | Lock acquired |
| :--- | :--- |
| `synchronized` instance method | **`this`** object |
| `static synchronized` method | **Class** object |

## 4. `ReentrantLock`

```java
import java.util.concurrent.locks.*;

Lock lock = new ReentrantLock();
lock.lock();
try {
    // critical section
} finally {
    lock.unlock();
}
```

## 5. `synchronized` vs `Lock`

| Feature | `synchronized` | `Lock` |
| :--- | :--- | :--- |
| **Unlocking** | Automatic | Explicit `unlock()` |
| **Ease of use** | Simpler | More flexible |
| **Advanced** | — | `tryLock()`, interruptible lock |

## 6. Rules

- Keep critical sections **small**.
- Always **`unlock()` in `finally`** when using manual locks.
- Use **one consistent lock** per shared invariant.
- Avoid **nested locks** when possible (deadlock risk).

## Takeaway

Lock shared state — not the entire application.

---

[Index](index.md) | [← Prev](05-shared-data-and-race-conditions.md) | [Next →](07-inter-thread-communication.md)
