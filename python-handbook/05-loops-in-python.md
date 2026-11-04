# Step 5. Loops in Python

Loops are used to repeat a block of code multiple times.

## 1. for Loop

- Used to iterate over a sequence (list, tuple, string, range, etc.)
- Used for a known number of iterations.

```python
for i in range(5):
    print(i)
```

**Output:** `0 1 2 3 4`

```mermaid
flowchart TD
  Start([Start]) --> Init[Initialization start]
  Init --> Cond{Condition True?}
  Cond -->|Yes| Block[Execute Block]
  Block --> Cond
  Cond -->|No| Exit[Exit Loop]
  Exit --> End([End])
```

## 2. while Loop

- Repeats a block while the condition is True.
- Used when the number of iterations is not known.

```python
count = 1
while count <= 5:
    print(count)
    count += 1
```

**Output:**

```
1
2
3
4
5
```

```mermaid
flowchart TD
  Start([Start]) --> Cond{Condition True?}
  Cond -->|Yes| Block[Execute Block]
  Block --> Cond
  Cond -->|No| Exit[Exit Loop]
  Exit --> End([End])
```

## 3. Loop control statements

- **break**: Terminates the loop completely.

```python
for i in range(5):
    if i == 3:
        break
    print(i)
# Output: 0 1 2
```

- **continue**: Skips the current iteration and continues with next.

```python
for i in range(5):
    if i == 2:
        continue
    print(i)
# Output: 0 1 3 4
```

- **pass**: Does nothing. Used as a placeholder for future code.

```python
for i in range(3):
    pass  # no error
```

- **else**: Executes when the loop completes normally (no break encountered).

```python
for i in range(3):
    print(i)
else:
    print("Loop Finished")
# Output: 0 1 2 Loop Finished
```

## 4. range() Function

Generates a sequence of numbers.

**Syntax:** `range(start, stop, step)`

## Key point

`start` is inclusive, `stop` is exclusive.

| range() | Output |
| :--- | :--- |
| `range(5)` | 0 1 2 3 4 |
| `range(1, 6)` | 1 2 3 4 5 |
| `range(2, 10, 2)` | 2 4 6 8 |
| `range(10, 0, -2)` | 10 8 6 4 2 |

Loops make your code powerful!

---

[Index](index.md) | [← Prev](04-input-and-conditional-statements.md) | [Next →](06-functions-in-python.md)
