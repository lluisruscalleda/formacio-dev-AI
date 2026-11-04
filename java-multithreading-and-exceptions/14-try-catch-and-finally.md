# Step 14. Try, Catch, and Finally

## 1. Basic Structure

```java
try {
    int value = Integer.parseInt("42");
} catch (NumberFormatException e) {
    System.out.println("Invalid number");
} finally {
    System.out.println("Cleanup");
}
```

## 2. `try`

- Contains code that may fail.
- On exception, control moves to a matching `catch`.

## 3. `catch`

- Handles a matching exception type.
- Multiple `catch` blocks allowed — **specific before general**.

## 4. `finally`

- Cleanup (close resources, release locks).
- Runs on normal and exceptional paths.
- Does **not** run if the JVM exits abnormally (e.g. `System.exit()`).

## 5. Multiple Catch Example

```java
try {
    FileReader fr = new FileReader("data.txt");
} catch (IOException e) {
    System.out.println("I/O error: " + e.getMessage());
} catch (Exception e) {
    System.out.println("General error: " + e.getMessage());
}
```

`IOException` must appear before `Exception`.

## 6. Multi-Catch

```java
try {
    // code
} catch (IOException | SQLException e) {
    System.out.println("I/O or SQL error: " + e.getMessage());
}
```

## 7. Common Mistakes

- **Empty catch** — swallows errors; hard to debug.
- **Catching `Exception` too broadly** — hides real bugs.
- **Returning from `finally`** — can suppress exceptions.

## Takeaway

Handle the exception meaningfully; keep cleanup in `finally`.

---

[Index](index.md) | [← Prev](13-exception-fundamentals-and-hierarchy.md) | [Next →](15-throw-throws-and-custom-exceptions.md)
