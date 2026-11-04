# Step 13. Exception Fundamentals and Hierarchy

## 1. What is an Exception?

- An event that **disrupts normal program flow**.
- In Java, represented as an **object** (subclass of `Throwable`).

## 2. Hierarchy

```mermaid
flowchart TB
    O[Object]
    T[Throwable]
    E[Error]
    X[Exception]
    R[RuntimeException — unchecked]
    C[Other checked exceptions]
    O --> T
    T --> E
    T --> X
    X --> R
    X --> C
```

## 3. Checked vs Unchecked

| Type | Description | Examples |
| :--- | :--- | :--- |
| **Checked** | Compiler requires catch or declare | `IOException`, `SQLException` |
| **Unchecked** | `RuntimeException` subclasses; no declare required | `NullPointerException`, `IllegalArgumentException` |

## 4. Error

- Serious JVM or system problem — usually **not** handled in application code.
- Example: `OutOfMemoryError`.

## 5. Common Exceptions

| Exception | Description |
| :--- | :--- |
| `IOException` | I/O failure (e.g. file not found). |
| `NumberFormatException` | Invalid numeric text. |
| `ArithmeticException` | Invalid arithmetic (e.g. divide by zero). |
| `IndexOutOfBoundsException` | Invalid index in array or list. |

## Takeaway

Catch exceptions you can handle; do not catch `Throwable` blindly.

---

[Index](index.md) | [← Prev](12-concurrency-problems-and-best-practices.md) | [Next →](14-try-catch-and-finally.md)
