# Step 16. Exception Propagation and Chaining

## 1. Propagation

- If a method does not catch an exception, it **propagates** up the call stack.
- Continues until a matching `catch` is found.
- If none is found, the thread terminates with an **uncaught exception**.

## 2. Call Stack Propagation

```mermaid
flowchart BT
    C[methodC throws IOException]
    B[methodB throws / does not catch]
    A[methodA try-catch handles]
    C --> B --> A
```

## 3. Propagation Example

```java
void load() throws IOException {
    readFile();
}

void run() {
    try {
        load();
    } catch (IOException e) {
        // recover or report
    }
}
```

## 4. Exception Chaining

Wrap a lower-level exception but **preserve the cause**:

```java
catch (IOException e) {
    throw new ServiceException("Unable to load config", e);
}
```

## 5. Useful Methods

| Method | Description |
| :--- | :--- |
| `getMessage()` | Detail message |
| `getCause()` | Original cause (`Throwable`) |
| `printStackTrace()` | Full stack trace for debugging |

## 6. Best Practice

- Add context when rethrowing or wrapping.
- Preserve the original cause.
- Log once at the right boundary.
- Do not swallow failures.

## Takeaway

Propagate when you cannot recover; preserve the root cause.

---

[Index](index.md) | [← Prev](15-throw-throws-and-custom-exceptions.md) | [Next →](17-try-with-resources.md)
