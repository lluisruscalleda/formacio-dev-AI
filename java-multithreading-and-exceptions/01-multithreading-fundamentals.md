# Step 1. Multithreading Fundamentals

## 1. What is a Thread?

- A thread is the smallest unit of execution inside a process.
- Multiple threads share process memory but have separate stacks.

## 2. Process vs Thread

| Term | Description |
| :--- | :--- |
| **Process** | Independent program, separate memory, heavier. |
| **Thread** | Unit inside a process, shared memory, lightweight. |

## 3. Why Multithreading?

- **Improves responsiveness** — e.g. UI stays responsive while work runs in the background.
- **Allows parallel tasks** — e.g. handle I/O and computation together.
- **Better CPU use** — keeps the CPU busy while some threads wait.
- **Useful for background work** — logging, prefetching, batch jobs.

## 4. Process with Multiple Threads

```mermaid
flowchart TB
  P[PROCESS]
  T1[Thread 1]
  T2[Thread 2]
  T3[Thread 3]
  S1[Stack T1]
  S2[Stack T2]
  S3[Stack T3]
  H[Shared Heap — process memory]
  P --> T1 & T2 & T3
  T1 --> S1
  T2 --> S2
  T3 --> S3
  S1 & S2 & S3 --> H
```

## 5. Concurrency vs Parallelism

| Term | Description |
| :--- | :--- |
| **Concurrency** | Tasks make progress by interleaving (time slicing). |
| **Parallelism** | Tasks execute at the same instant on multiple cores. |

## 6. Java Entry Point

- The `main()` method runs on the **main** thread.

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(Thread.currentThread().getName());
        // Output: main
    }
}
```

## Takeaway

Process owns resources; threads perform work.

---

[Index](index.md) | [Next →](02-thread-lifecycle-and-states.md)
