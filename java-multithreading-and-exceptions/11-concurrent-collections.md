# Step 11. Concurrent Collections

## 1. Why Concurrent Collections?

Designed for safe concurrent access with better scalability than a single global synchronized wrapper.

## 2. Important Types

| Collection | Use case |
| :--- | :--- |
| `ConcurrentHashMap` | Concurrent key/value updates |
| `CopyOnWriteArrayList` | Many reads, few writes |
| `ConcurrentLinkedQueue` | Non-blocking FIFO queue |
| `BlockingQueue` | Waits when empty or full |
| `ConcurrentSkipListMap` | Sorted concurrent map |

## 3. `ConcurrentHashMap`

```java
ConcurrentHashMap<String, Integer> scores = new ConcurrentHashMap<>();

scores.put("A", 10);
scores.merge("A", 5, Integer::sum);
scores.computeIfAbsent("B", k -> 0);
```

## 4. `BlockingQueue` (Producer / Consumer)

```java
BlockingQueue<String> queue = new ArrayBlockingQueue<>(10);

queue.put("job");          // waits if full
String job = queue.take(); // waits if empty
```

## 5. Comparison

| Implementation | Thread safety |
| :--- | :--- |
| `HashMap` | Not thread-safe |
| `Collections.synchronizedMap` | One lock for entire map |
| `ConcurrentHashMap` | Fine-grained / high-concurrency ops |

## 6. Rules

- Prefer atomic API methods: `putIfAbsent`, `compute`, `merge`.
- Check-then-act on shared maps still needs an **atomic** collection method.

## Takeaway

Choose the collection built for the access pattern.

---

[Index](index.md) | [← Prev](10-callable-future-and-completablefuture.md) | [Next →](12-concurrency-problems-and-best-practices.md)
