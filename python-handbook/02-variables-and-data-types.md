# Step 2. Variables & Data Types

## What is a Variable?

- A variable is a container that stores data values in a program.

## Memory Tip

Think of a variable as a box with a name and a value.

Example: a box labeled `name` containing the value `"Abhi"`.

## Rules for Naming Variables

- Can contain letters (a-z, A-Z), digits (0-9) and underscore (`_`)
- Must start with a letter or underscore
- Cannot start with a digit
- Case-sensitive (`name`, `Name` and `NAME` are different)
- Cannot use Python keywords (like `if`, `else`, `for`, `class`, etc.)

## Built-in Data Types

| Data Type | Description | Example | `type()` Output |
| :--- | :--- | :--- | :--- |
| `int` | Integer numbers | `10`, `-25`, `1000` | `<class 'int'>` |
| `float` | Decimal numbers | `10.5`, `-3.14`, `0.001` | `<class 'float'>` |
| `str` | Text / String | `"Hello"`, `'Python'` | `<class 'str'>` |
| `bool` | Boolean (True / False) | `True`, `False` | `<class 'bool'>` |
| `NoneType` | Special type (no value) | `None` | `<class 'NoneType'>` |

## Example

```python
name = "Abhi"        # String
age = 22             # Integer
height = 5.9         # Float
is_student = True    # Boolean
marks = None         # NoneType
```

## Using type() Function

We can use `type()` to find the data type of any value.

```python
type(name)         # <class 'str'>
type(age)          # <class 'int'>
type(height)       # <class 'float'>
type(is_student)   # <class 'bool'>
type(marks)        # <class 'NoneType'>
```

## Key point

Python is dynamically typed, meaning we don't need to declare the type of a variable.

---

[Index](index.md) | [← Prev](01-introduction-to-python.md) | [Next →](03-operators.md)
