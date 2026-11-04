# Step 11. Exception Handling in Python

Exceptions help handle errors gracefully without crashing!

## 1. What is Exception?

- An exception is an error that occurs during the execution of a program.
- Python provides a way to handle these errors so the program doesn't crash.

## 2. Basic Syntax

```python
try:
    # code that might raise exception
except ExceptionType:
    # handle the exception
else:
    # runs if no exception occurs
finally:
    # always runs
```

## 3. Simple Example

```python
try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print("Result = ", result)
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("Execution completed.")
```

The `finally` block runs always!

## 4. Else and Finally in Action

- `else` runs only if no exception occurs.
- `finally` runs always, exception or not.

```python
try:
    x = int(input("Enter a number: "))
    print("Number is ", x)
except ValueError:
    print("Invalid input!")
else:
    print("No exception occurred.")
finally:
    print("This will always run.")
```

- `else` runs only when try block is successful.
- `finally` runs always!

## 5. Multiple Except Blocks

```python
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    print("Result = ", a / b)
except ZeroDivisionError:
    print("Denominator cannot be zero!")
except ValueError:
    print("Please enter valid integers!")
except Exception as e:
    print("Some other error occurred:", e)
```

## 6. Common Built-in Exceptions

| Exception | Description |
| :--- | :--- |
| `ZeroDivisionError` | Raised when division by zero occurs |
| `ValueError` | Raised when a function gets an argument of correct type but inappropriate value |
| `TypeError` | Raised when operation or function is applied to inappropriate type |
| `FileNotFoundError` | Raised when a file is not found |
| `IndexError` | Raised when index is out of range |
| `KeyError` | Raised when key is not found in dictionary |

## 7. Raising Exceptions

- We can raise exceptions manually using `raise`.
- Useful to enforce conditions in our code.

```python
def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or above!")
    print("Access granted")

check_age(16)   # Raises ValueError
```

## 8. Custom Exception

- We can create our own exception by creating a new class.
- It should be inherited from the `Exception` class.

```python
class InvalidAgeError(Exception):
    pass

def validate_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError("Invalid age!")

try:
    validate_age(200)
except InvalidAgeError as e:
    print("Custom Exception: ", e)
```

Custom exceptions make code more meaningful!

## Tip

Handle exceptions, don't ignore them. Your program will become more reliable and user friendly!

---

[Index](index.md) | [← Prev](10-file-handling-in-python.md) | [Next →](12-modules-in-python.md)
