# Step 8. Collections in Python

Python has four main collection data types: List, Tuple, Set and Dictionary.

Collections are used to store multiple items in a single variable.

## Comparison

| Feature | List | Tuple | Set | Dictionary |
| :--- | :--- | :--- | :--- | :--- |
| **Syntax** | `[ ]` | `( )` | `{ }` | `{ key : value }` |
| **Ordered** | Yes | Yes | No | Yes (Python 3.7+) |
| **Mutable** | Yes | No | No* (but items are unique) | Yes |
| **Allows Duplicates** | Yes | Yes | No | Keys - No / Values - Yes |
| **Indexing / Slicing** | Yes | Yes | No | Keys - No / Values - Yes |
| **Heterogeneous Data** | Yes | Yes | Yes | Yes |
| **Use Case** | Store ordered collection of items | Store fixed collection (can't change) | Store unique items (Unordered) | Store key-value pairs (mapping) |

## 1. List (Mutable, Ordered)

- Defined using square brackets `[ ]`.
- Can contain duplicate values.
- Example: `fruits = ["apple", "banana", "mango", "apple"]`

**Common methods:**

- `append()` → add item at end
- `insert(i, x)` → insert at index i
- `remove(x)` → remove first occurrence
- `pop(i)` → remove & return item at i
- `index(x)` → return index of first occurrence
- `count(x)` → count occurrence
- `sort()` → sort the list
- `reverse()` → reverse the list

**List indexing:** for elements A, B, C, D — positive indices 0, 1, 2, 3; negative -4, -3, -2, -1.

## 2. Tuple (Immutable, Ordered)

- Defined using parentheses `( )`.
- Once created, cannot be changed.
- Example: `days = ("Mon", "Tue", "Wed", "Thu")`

**Common methods:**

- `count(x)` → count occurrence
- `index(x)` → return index

Tuples are faster than lists.

## 3. Set (Immutable, Unordered)

- Defined using curly braces `{ }`.
- Stores only unique items.
- Example: `nums = { 1, 2, 3, 3, 4, 5 }` → `{ 1, 2, 3, 4, 5 }`

**Common methods:**

- `add(x)` → add item
- `remove(x)` → remove item (error if not present)
- `discard(x)` → remove item (no error if not present)
- `union(s)` → combine two sets
- `intersection(s)` → common items
- `difference(s)` → items in first set not in second

Set operations: `A U B` → union; `A ∩ B` → intersection; `A - B` → difference.

## 4. Dictionary (Mutable, Ordered)

- Stores data in `key : value` pairs.
- Keys must be unique and immutable (string, number, tuple).
- Example: `student = {"name": "Abhi", "age": 22, "city": "Pune"}`

**Common methods:**

- `keys()` → return all keys
- `values()` → return all values
- `items()` → return key-value pairs
- `get(key)` → return value for key
- `update(d)` → update dictionary with d
- `pop(key)` → remove key and return value
- `clear()` → remove all items

## Tip

Choose the right collection for the right job! Understand the differences to write efficient Python code.

---

[Index](index.md) | [← Prev](07-strings-in-python.md) | [Next →](09-dictionary-in-python.md)
