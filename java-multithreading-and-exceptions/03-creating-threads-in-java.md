# Step 3. Creating Threads in Java

## 1. Method 1 — Extend `Thread`

Define the task in `run()`:

```java
class Task extends Thread {
    @Override
    public void run() {
        System.out.println("Task running");
    }
}

new Task().start();
```

## 2. Method 2 — Implement `Runnable`

Pass a task to a `Thread` (preferred for flexibility):

```java
class Task implements Runnable {
    @Override
    public void run() {
        System.out.println("Task running");
    }
}

Thread t = new Thread(new Task());
t.start();
```

## 3. Lambda Form

```java
Thread t = new Thread(() -> System.out.println("Running"));
t.start();
```

## 4. `Thread` vs `Runnable`

| Feature | Extend `Thread` | Implement `Runnable` |
| :--- | :--- | :--- |
| **How to use** | Extend `Thread` | Implement `Runnable` |
| **Design** | Inheritance | Composition |
| **Task coupling** | Task tied to thread type | Reusable task, separate from thread |
| **Preferred** | Not preferred | Preferred (more flexible) |

## 5. `start()` vs `run()`

| Method | Behavior |
| :--- | :--- |
| **`start()`** | Creates a new call stack and invokes `run()` on a new thread. |
| **`run()`** | Normal method call on the **current** thread — no new thread. |

## 6. Naming a Thread

```java
Runnable task = () -> System.out.println("Work");
Thread worker = new Thread(task, "worker-1");
worker.start();
```

## Takeaway

Prefer `Runnable`: separate task logic from thread management.

---

[Index](index.md) | [← Prev](02-thread-lifecycle-and-states.md) | [Next →](04-thread-control-methods.md)
