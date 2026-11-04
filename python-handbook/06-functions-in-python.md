# Step 6. Functions in Python

Functions are blocks of code that perform a specific task. They help in code reusability and make programs organized.

**DRY Principle:** Don't Repeat Yourself

## 1. Defining a Function

**Syntax:**

```python
def function_name(parameters):
    # body of the function
    return value
```

**Example:**

```python
def add(a, b):         # parameters
    sum = a + b        # statement
    return sum         # return statement

result = add(10, 20)
print(result)          # Output: 30
```

## 2. Function Call

Functions are executed when they are called.

```python
add(5, 7)  # function call
```

Note: A function is not executed until it is called.

## 3. Parameters and Arguments

- **Parameters:** Variables listed in the function definition.
- **Arguments:** Values passed to the function when calling it.

```python
def greet(name):       # 'name' is parameter
    print("Hello", name)

greet("Abhi")          # "Abhi" is argument; function call
```

## 4. Return Statement

- The return statement sends a result back to the caller.
- A function can return only one value.

```python
def square(x):
    return x * x

num = square(6)
print(num)             # Output: 36
```

## 5. Default Arguments

We can provide default value to parameters.

```python
def greet(name, msg="Hello"):
    print(msg, name)

greet("Abhi")          # Hello Abhi
greet("Abhi", "Hi")    # Hi Abhi
```

## 6. Keyword Arguments

We can pass arguments using parameter name.

```python
def info(name, age):
    print(name, age)

info(age=22, name="Abhi")  # Abhi 22
```

## 7. Lambda Function (Anonymous Function)

Small one-line functions using lambda keyword.

**Syntax:** `lambda arguments: expression`

```python
square = lambda x: x * x
print(square(5))       # Output: 25
```

## 8. Multiple Return Values

A function can return more than one value as a tuple.

```python
def operations(a, b):
    return a + b, a - b, a * b

x, y, z = operations(5, 3)
print(x, y, z)         # 8 2 15
```

## Key point

Functions make your code modular, reusable and easy to maintain.

---

[Index](index.md) | [← Prev](05-loops-in-python.md) | [Next →](07-strings-in-python.md)
