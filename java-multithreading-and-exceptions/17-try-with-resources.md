# Step 17. Try-With-Resources

## 1. Purpose

- Automatically closes resources that implement **`AutoCloseable`**.
- Ensures close even when an exception occurs in the `try` block.

## 2. Code Example

```java
try (BufferedReader reader =
        Files.newBufferedReader(Path.of("data.txt"))) {
    System.out.println(reader.readLine());
} catch (IOException e) {
    System.out.println("Could not read file");
}
```

## 3. Resource Flow

```mermaid
flowchart LR
    O[Open resource] --> U[Use in try block]
    U --> C[Auto-close at end]
```

## 4. Multiple Resources

```java
try (InputStream in = Files.newInputStream(Path.of("input.txt"));
     OutputStream out = Files.newOutputStream(Path.of("output.txt"))) {
    // copy data
} catch (IOException e) {
    System.out.println("Copy failed");
}
```

Resources close in **reverse order** of declaration.

## 5. `AutoCloseable` vs `Closeable`

| Interface | Description |
| :--- | :--- |
| **AutoCloseable** | General cleanup; `close()` may throw any `Exception`. |
| **Closeable** | I/O resources; `close()` throws `IOException`. |

## 6. Benefits

- Less boilerplate than manual `close()` in `finally`.
- Reliable cleanup; fewer resource leaks.

## 7. Note

Avoid returning a resource from inside try-with-resources if the caller must keep it open.

## Takeaway

Use try-with-resources for files, streams, and other closeable resources.

---

[Index](index.md) | [← Prev](16-exception-propagation-and-chaining.md) | [Next →](18-exception-best-practices-and-quick-review.md)
