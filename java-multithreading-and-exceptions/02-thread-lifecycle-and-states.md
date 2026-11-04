# Step 2. Thread Lifecycle and States

## 1. Java Thread States

| State | Description |
| :--- | :--- |
| **NEW** | Thread object created, not started. |
| **RUNNABLE** | Ready to run or currently running. |
| **BLOCKED** | Waiting to enter a `synchronized` block or method. |
| **WAITING** | Waiting indefinitely for another thread (e.g. `wait()`). |
| **TIMED_WAITING** | Waiting for a fixed time (e.g. `sleep()`, timed `wait()`). |
| **TERMINATED** | Execution completed. |

## 2. State Flow

```mermaid
stateDiagram-v2
    [*] --> NEW
    NEW --> RUNNABLE: start()
    RUNNABLE --> TERMINATED: run() completes
    RUNNABLE --> BLOCKED: waiting for lock
    BLOCKED --> RUNNABLE: lock acquired
    RUNNABLE --> WAITING: wait()
    WAITING --> RUNNABLE: notify() / notifyAll()
    RUNNABLE --> TIMED_WAITING: sleep(ms) / timed wait
    TIMED_WAITING --> RUNNABLE: timeout or notify
```

## 3. Common Transitions

| Action / Method | Transition |
| :--- | :--- |
| `start()` | NEW → RUNNABLE |
| `sleep(ms)` | RUNNABLE → TIMED_WAITING |
| `wait()` | RUNNABLE → WAITING |
| `notify()` / `notifyAll()` | WAITING → RUNNABLE |
| Lock acquired (`synchronized`) | BLOCKED → RUNNABLE |

## 4. Example

```java
Thread t = new Thread(() -> System.out.println("Work"));
System.out.println(t.getState()); // NEW
t.start();
t.join();
System.out.println(t.getState()); // TERMINATED
```

## 5. Important

- Call **`start()`**, not **`run()`**, to begin a new thread.
- A thread can be **started only once**; calling `start()` again throws `IllegalThreadStateException`.

## Takeaway

Know the state before you debug blocking or “stuck” threads.

---

[Index](index.md) | [← Prev](01-multithreading-fundamentals.md) | [Next →](03-creating-threads-in-java.md)
