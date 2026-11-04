# Step 10. Callable, Future, and CompletableFuture

## 1. `Runnable` vs `Callable`

| Feature | `Runnable` | `Callable<V>` |
| :--- | :--- | :--- |
| **Method** | `run()` | `call()` |
| **Result** | none | returns `V` |
| **Checked exception** | cannot declare | may throw checked exception |

## 2. `Callable` + `Future`

```java
ExecutorService pool = Executors.newFixedThreadPool(2);
Callable<Integer> task = () -> 40 + 2;
Future<Integer> future = pool.submit(task);
int result = future.get(); // blocks until ready
pool.shutdown();
```

## 3. `Future` Methods

| Method | Description |
| :--- | :--- |
| `get()` | Wait and return result. |
| `get(timeout, unit)` | Bounded wait. |
| `isDone()` | Whether computation finished. |
| `cancel(true)` | Request cancellation (may interrupt). |

## 4. `CompletableFuture`

```java
CompletableFuture.supplyAsync(() -> "Java")
    .thenApply(s -> s + " Threads")
    .thenAccept(System.out::println)
    .exceptionally(ex -> {
        ex.printStackTrace();
        return null;
    });
```

## 5. Combining Stages

| Method | Description |
| :--- | :--- |
| `thenApply(fn)` | Transform result. |
| `thenCompose(fn)` | Chain another async task (flatten). |
| `thenCombine(other, fn)` | Combine two futures’ results. |
| `allOf(f1, f2, ...)` | Wait for many futures. |

## 6. Note

- Avoid blocking `get()` inside async pipelines when you can chain stages instead.

## Takeaway

`Callable` returns a result; `CompletableFuture` composes async work.

---

[Index](index.md) | [← Prev](09-executors-and-thread-pools.md) | [Next →](11-concurrent-collections.md)
