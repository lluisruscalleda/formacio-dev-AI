# Step 5. Shared Data and Race Conditions

## 1. Shared Mutable State

- Threads can read and write the same object or variable.
- Without coordination, updates can be lost or inconsistent.

## 2. Race Condition

- The final result depends on **unpredictable** thread interleaving.
- Occurs when threads access and modify shared data without proper synchronization.

## 3. Unsafe Counter

```java
class Counter {
    int count = 0;
    void increment() {
        count++; // not atomic
    }
}
```

`count++` is three steps: **read → add 1 → write**.

## 4. Lost Update

| Step | Thread A | Thread B | `count` |
| :--- | :--- | :--- | :--- |
| Start | | | 5 |
| Read | reads 5 | reads 5 | 5 |
| Write | writes 6 | writes 6 | **6** (expected 7) |

## 5. Critical Section

- Code that accesses shared mutable state must run **one thread at a time**.

## 6. Visibility vs Atomicity

| Aspect | Meaning |
| :--- | :--- |
| **Visibility** | One thread sees another thread’s writes. |
| **Atomicity** | An operation completes as a single indivisible step. |

## 7. Safer Choices

1. `synchronized`
2. `Lock` (`ReentrantLock`)
3. `AtomicInteger` and other atomics
4. **Immutability** (`final` fields, immutable objects)
5. **Thread confinement** (data used by one thread only)

## Takeaway

Shared mutable data creates races — protect the critical section.

---

[Index](index.md) | [← Prev](04-thread-control-methods.md) | [Next →](06-synchronization-and-locks.md)
