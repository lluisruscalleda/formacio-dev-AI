# Step 4. Input & Conditional Statements

## Input in Python

- The `input()` function is used to take input from the user.
- By default, `input()` returns data as a string.

**Syntax:** `name = input("Enter something: ")`

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
# int() is used to convert string to integer
```

## if...else flowchart

```mermaid
flowchart TD
  Start([Start]) --> Cond{Condition?}
  Cond -->|Yes| IfBlock[Execute if block]
  Cond -->|No| ElseBlock[Execute else block]
  IfBlock --> End([End])
  ElseBlock --> End
```

## if, elif, else

- **`if`**: executes block if condition is True.
- **`elif`**: checks another condition if the previous was False.
- **`else`**: executes if all previous conditions are False.

```python
if condition1:        # checked first
    statement1
elif condition2:      # checked if condition1 is False
    statement2
elif condition3:      # checked if condition2 is False
    statement3
else:                 # if none of the above condition is True
    statement4
```

## Real example

Program to check vote eligibility based on age.

```python
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
elif age > 0:
    print("You are not eligible yet.")
else:
    print("Invalid age entered.")
```

## Nested if

An if statement inside another if statement.

```python
if condition1:
    if condition2:    # inner if is executed only if outer if condition is True
        statement1
    else:
        statement2
else:
    statement3
```

## Notes

- In Python, indentation is very important.
- Use 4 spaces for each block.
- Any non-zero value is True in Python.
- `0`, `False`, `None`, `""`, `[]`, `{}` are considered False.

## Tip

Always think: What should happen if condition is True? And what if it is False?

---

[Index](index.md) | [← Prev](03-operators.md) | [Next →](05-loops-in-python.md)
