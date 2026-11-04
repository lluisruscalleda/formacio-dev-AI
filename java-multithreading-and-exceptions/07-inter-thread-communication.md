# Step 7. Inter-Thread Communication

## 1. Why Communication?

Threads sometimes need to **wait for a condition** instead of busy polling.

## 2. Core Methods (`Object`)

| Method | Description |
| :--- | :--- |
| `wait()` | Releases monitor and enters WAITING. |
| `wait(ms)` | Timed wait on the monitor. |
| `notify()` | Wakes one waiting thread. |
| `notifyAll()` | Wakes all waiting threads. |

## 3. Golden Rules

- Call `wait` / `notify` / `notifyAll` only while holding the **same object’s monitor**.
- Use them inside **`synchronized`** code.
- Test the condition in a **`while` loop**, not `if` (spurious wakeups).

## 4. Waiting Pattern

```java
synchronized (lock) {
    while (!condition) {
        lock.wait();
    }
    // use shared data
}
```

## 5. Signalling Pattern

```java
synchronized (lock) {
    condition = true;
    lock.notifyAll();
}
```

## 6. Flow

```mermaid
sequenceDiagram
    participant C as Consumer
    participant L as lock / buffer
    participant P as Producer
    C->>L: check condition
    alt not ready
        C->>L: wait() releases lock
        P->>L: update data
        P->>L: notifyAll()
        C->>L: reacquire lock
    end
    C->>L: consume
```

**Note:** `wait()` releases the monitor; `Thread.sleep()` does **not**.

## Takeaway

Wait in a `while` loop; notify only after changing shared state.

---

[Index](index.md) | [← Prev](06-synchronization-and-locks.md) | [Next →](08-volatile-and-atomic-variables.md)
