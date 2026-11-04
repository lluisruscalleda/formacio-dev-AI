# Step 7. Strings in Python

Strings are immutable sequence of characters enclosed in `' '` or `" "`.

## 1. What is String?

- String is a sequence of characters.
- In Python, we can use single quotes (`' '`), double quotes (`" "`), or triple quotes (`''' '''`).
- Strings are immutable (cannot be changed).

```python
s1 = 'Hello'
s2 = "Python"
s3 = '''Multi Line String'''
```

## 2. Indexing in String

- Index starts from 0.
- Negative index starts from -1 (right to left).
- Access using `s[index]`.

For `s = "HELLO"`:

| Index | 0 | 1 | 2 | 3 | 4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Char** | H | E | L | L | O |
| **Neg. Index** | -5 | -4 | -3 | -2 | -1 |

```python
s = "HELLO"
print(s[0])   # H
print(s[4])   # O
print(s[-1])  # O
print(s[-5])  # H
```

## 3. Slicing in String

Extract part of a string using `s[start : stop : step]`.

For `s = "PYTHON"`: indices 0–5 forward, -6 to -1 backward.

```python
s = "PYTHON"
s[0:6]    # -> PYTHON   # full string
s[0:3]    # -> PYT      # start to 3-1
s[2:6]    # -> THON     # 2 to end
s[1:5:2]  # -> YH       # step = 2
s[::-1]   # -> NOHTYP   # reverse string
```

## 4. Common String Methods

| Method | Description | Example | Output |
| :--- | :--- | :--- | :--- |
| `len(s)` | Length of string | `len("Hello")` | `5` |
| `s.upper()` | Convert to upper case | `"hello".upper()` | `"HELLO"` |
| `s.lower()` | Convert to lower case | `"HELLO".lower()` | `"hello"` |
| `s.capitalize()` | First char upper, rest lower | `"python".capitalize()` | `"Python"` |
| `s.title()` | First char of each word upper | `"python is fun".title()` | `"Python Is Fun"` |
| `s.strip()` | Remove leading & trailing spaces | `" abhi ".strip()` | `"abhi"` |
| `s.replace(a, b)` | Replace a with b | `"one two one".replace("one", "1")` | `"1 two 1"` |
| `s.split()` | Split string into list | `"a,b,c".split(",")` | `['a', 'b', 'c']` |
| `"sep".join(list)` | Join list into string | `"-".join(["a", "b", "c"])` | `"a-b-c"` |

## 5. String Formatting

**Old style:**

```python
name = "Abhi"
age = 22
print("My name is %s and age is %d" % (name, age))
```

**f-string (Recommended):**

```python
print(f"My name is {name} and age is {age}")
```

**format():**

```python
print("My name is {} and age is {}".format(name, age))
```

## 6. Escape Characters

| Escape | Meaning |
| :--- | :--- |
| `\n` | New line |
| `\t` | Tab |
| `\'` | Single quote |
| `\"` | Double quote |
| `\\` | Backslash |
| `\r` | Carriage return |
| `\b` | Backspace |
| `\f` | Form feed |

```python
print("Hello\nPython")
# Output:
# Hello
# Python
```

## Key point

Strings are Everywhere! Master them and your Python journey becomes smoother.

---

[Index](index.md) | [← Prev](06-functions-in-python.md) | [Next →](08-collections-in-python.md)
