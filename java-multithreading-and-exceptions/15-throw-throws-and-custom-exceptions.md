# Step 15. Throw, Throws, and Custom Exceptions

## 1. `throw`

Explicitly creates and throws an exception:

```java
throw new IllegalArgumentException("age must be positive");
```

## 2. `throws`

Declares possible exceptions in the method signature:

```java
void readFile() throws IOException {
    // read file
}
```

## 3. Comparison

| Keyword | Where | Purpose |
| :--- | :--- | :--- |
| **`throw`** | Inside method body | Throws one exception instance |
| **`throws`** | Method declaration | Lists possible exception types |

## 4. Custom Checked Exception

```java
class InvalidAgeException extends Exception {
    InvalidAgeException(String message) {
        super(message);
    }
}
```

## 5. Use It

```java
if (age < 18) {
    throw new InvalidAgeException("Must be 18 or older");
}
```

## 6. Checked vs Unchecked

- **Checked** — recoverable conditions where the caller can act (e.g. missing file).
- **Unchecked** (`RuntimeException`) — invalid arguments, programming errors, failed preconditions.

## Takeaway

`throw` raises it; `throws` declares it.

---

[Index](index.md) | [← Prev](14-try-catch-and-finally.md) | [Next →](16-exception-propagation-and-chaining.md)
