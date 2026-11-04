# Step 3. Operators

Operators are used to perform operations on variables and values.

## 1. Arithmetic Operators

| Symbol | Meaning |
| :--- | :--- |
| `+` | Addition |
| `-` | Sub |
| `*` | Mul |
| `/` | Div |
| `//` | Floor Div |
| `%` | Mod |
| `**` | Exponent |

Examples:

- `7 / 2 = 3.5`
- `7 // 2 = 3`
- `7 % 2 = 1`
- `2 ** 3 = 8`

## 2. Comparison Operators

| Symbol | Meaning |
| :--- | :--- |
| `==` | Equal |
| `!=` | Not Equal |
| `>` | Greater |
| `<` | Less |
| `>=` | Greater or Equal |
| `<=` | Less or Equal |

## 3. Assignment Operators

| Symbol | Meaning |
| :--- | :--- |
| `=` | Assign |
| `+=` | Add Assign |
| `-=` | Sub Assign |
| `*=` | Mul Assign |
| `/=` | Div Assign |
| `//=` | Floor Div Assign |
| `%=` | Mod Assign |
| `**=` | Exponent Assign |

Example: `a = 5`, `a += 3` (means `a = a + 3`)

## 4. Logical Operators

- **`and`**: Returns True if both are True.
- **`or`**: Returns True if any one is True.
- **`not`**: Reverses the result.

## 5. Membership Operators

- **`in`**: Returns True if value is present in the sequence.
- **`not in`**: Returns True if value is not present in the sequence.

## 6. Identity Operators

- **`is`**: Returns True if both variables point to the same object.
- **`is not`**: Returns True if both variables do not point to the same object.

## 7. Bitwise Operators (used with integers)

| Symbol | Meaning |
| :--- | :--- |
| `&` | AND |
| `\|` | OR |
| `^` | XOR |
| `~` | NOT |
| `<<` | Left Shift |
| `>>` | Right Shift |

## Quick examples

**Arithmetic:**

```python
a = 10
b = 3
# a + b = 13
# a // b = 3
# a % b = 1
# a ** b = 1000
```

**Comparison:**

- `5 > 3` → True
- `5 == 5` → True
- `5 != 3` → True

**Logical:**

- `True and False` → False
- `True or False` → True
- `not True` → False

**Membership:**

- `'a' in 'python'` → True
- `'z' not in 'python'` → True

**Identity:**

```python
x = 10
y = 10
# x is y -> True
```

## Interview Tip

**Difference between `==` and `is`:**

- `==` checks value equality (contents are same or not)
- `is` checks identity (both point to the same object in memory)

```python
a = [1, 2, 3]
b = [1, 2, 3]
# a == b -> True
# a is b -> False
```

Operators are the building blocks of any program. Master them!

---

[Index](index.md) | [← Prev](02-variables-and-data-types.md) | [Next →](04-input-and-conditional-statements.md)
