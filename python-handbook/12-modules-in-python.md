# Step 12. Modules in Python

Modules help us organize code into reusable files!

## 1. What is a Module?

- A module is a file containing Python code (functions, classes, variables).
- We can import and reuse code from other modules.
- Every Python file is a module.

**`mymath.py`:**

```python
def add(a, b):
    return a + b

def sub(a, b):
    return a - b
```

We can import this module in another file.

**`main.py`:**

```python
import mymath
result = mymath.add(5, 3)
print(result)
```

## 2. Creating a Module

- Create a Python file with a `.py` extension.
- Write functions, classes, and variables in it.

**Example: `mymath.py`**

```python
def add(a, b):
    return a + b

def mul(a, b):
    return a * b

PI = 3.14159
```

This file is now a module named `mymath`.

## 3. Importing Modules

We use the `import` statement. There are two main ways to import:

**(a) Import the whole module:**

```python
import mymath
print(mymath.add(2, 3))
print(mymath.PI)
```

**(b) Import specific items:**

```python
from mymath import add, mul
print(add(2, 3))
print(mul(2, 3))
```

Using specific import makes code shorter and easier to read.

## 4. Using 'as' Keyword

We can use `as` to give an alias to a module.

```python
import mymath as mm
print(mm.add(4, 5))
print(mm.PI)
```

`mm` is an alias for `mymath`.

## 5. Built-in Modules

Python has many built-in modules that are ready to use without creation.

| Module | Purpose |
| :--- | :--- |
| `math` | Mathematical functions |
| `random` | Generate random numbers |
| `datetime` | Work with dates and times |
| `os` | Interact with operating system |
| `sys` | System-specific parameters |

No need to create these modules, they are ready to use!

## 6. Example — Using Built-in Module

Using the `math` module.

```python
import math
print(math.sqrt(16))  # 4.0
print(math.pi)        # 3.141592653589793
```

## 7. The `__name__` Variable

Every Python module has a special variable called `__name__`.

- When a module is run directly, `__name__` is set to `"__main__"`.
- Otherwise, it is set to the module's name.

**Example: `mymodule.py`**

```python
def greet():
    print("Hello from module!")

if __name__ == "__main__":
    greet()  # Runs only if file is executed directly
```

Good for testing code in a module.

## 8. Benefits of Modules

- Improves code readability and organization.
- Encourages code reusability.
- Makes large programs easier to manage.
- Promotes teamwork (multiple developers can work on different modules).

## Tips

- Keep module names short and meaningful.
- Avoid naming your module the same as built-in modules.
- Use relative paths or packages for large projects.

## Key point

Modules are building blocks of Python programs.

---

[Index](index.md) | [← Prev](11-exception-handling-in-python.md) | [Next →](13-packages-in-python.md)
