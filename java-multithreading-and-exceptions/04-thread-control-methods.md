# Step 4. Thread Control Methods

## 1. `sleep()`

- Pauses the **current** thread for a specified time.
- Throws `InterruptedException`.

```java
try {
    Thread.sleep(1000); // pause 1 second
} catch (InterruptedException e) {
    Thread.currentThread().interrupt();
}
```

## 2. `join()`

- Waits for another thread to finish.
- The calling thread blocks until the target completes.

```java
Thread worker = new Thread(() -> {
    // task
});
worker.start();
worker.join(); // wait for worker
```

## 3. `interrupt()`

- Sends an interrupt **request**; the target should stop cooperatively.

```java
worker.interrupt();

// Inside the worker task:
if (Thread.currentThread().isInterrupted()) {
    return;
}
```

## 4. Useful Thread Methods

| Method | Description |
| :--- | :--- |
| `Thread.currentThread()` | Returns the currently executing thread. |
| `getName()` / `setName()` | Read or change the thread name. |
| `isAlive()` | `true` if started and not yet terminated. |
| `getState()` | Current lifecycle state. |

## 5. Priority

- Set with `setPriority(1 .. 10)` or constants `MIN_PRIORITY` (1), `NORM_PRIORITY` (5), `MAX_PRIORITY` (10).
- Priority is only a **hint** to the JVM — never rely on it for correctness.

## 6. Daemon Thread

- Background thread (e.g. helper work); JVM may exit when all **non-daemon** threads finish.
- Call `setDaemon(true)` **before** `start()`.

```java
Thread worker = new Thread(task);
worker.setDaemon(true);
worker.start();
```

## Takeaway

Coordinate execution with `join()`; cancel cooperatively with `interrupt()`.

---

[Index](index.md) | [← Prev](03-creating-threads-in-java.md) | [Next →](05-shared-data-and-race-conditions.md)
