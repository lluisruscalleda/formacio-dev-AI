# Step 18. Exception Best Practices and Quick Review

## 1. Catch Only What You Can Handle; Be Specific

```java
try {
    riskyOperation();
} catch (IOException e) {
    handleIOException(e);
}
```

- Catch **specific** types.
- Handle only what you can fix.
- Avoid catching generic `Exception` unless necessary.

## 2. Never Ignore Exceptions Silently

```java
try {
    doWork();
} catch (Exception e) {
    // DO NOT leave empty
}
```

- No empty catch blocks.
- At minimum **log** or **rethrow**.

## 3. Preserve Interruption

```java
catch (InterruptedException e) {
    Thread.currentThread().interrupt();
    return;
}
```

- Restore interrupt status.
- Do not swallow `InterruptedException`.

## 4. Prefer Try-With-Resources

```java
try (BufferedReader br = new BufferedReader(new FileReader("data.txt"))) {
    String line = br.readLine();
} catch (IOException e) {
    handleIOException(e);
}
```

Automatic close for `AutoCloseable` resources.

## 5. Throw Meaningful Exceptions

```java
if (age < 0) {
    throw new IllegalArgumentException("Age cannot be negative: " + age);
}
```

- Clear messages and context.
- When wrapping, pass the original cause: `new RuntimeException("Failed to process user", e)`.

## 6. Do Not Use Exceptions for Control Flow

- Exceptions are for **exceptional** situations.
- Validate input with normal conditionals.

## 7. Logging Tips

- Include operation name, IDs, useful parameters.
- Avoid log-and-rethrow at every layer (noisy logs).
- Do not log passwords, tokens, or sensitive data.

## 8. Quick Comparison

| Concept | Key point |
| :--- | :--- |
| **Checked exception** | Must catch or declare (compile-time). |
| **Unchecked exception** | Programming / input / precondition errors at runtime. |
| **`finally` block** | Cleanup whether or not an exception occurred. |
| **try-with-resources** | Automatic resource close. |

## Takeaway

Clear handling + preserved cause + reliable cleanup = robust Java code.

---

[Index](index.md) | [← Prev](17-try-with-resources.md)
