# Step 9. Dictionary in Python

Dictionary stores data in key : value pairs.

## 1. What is Dictionary?

- A dictionary is a collection of key : value pairs.
- **Keys:** Must be unique and immutable (string, number, tuple).
- **Values:** Can be of any data type.
- Dictionaries are mutable.

```python
student = {
    "name" : "Abhi",
    "age"  : 22,
    "city" : "Pune"
}
```

## 2. Creating Dictionary

- Using curly braces `{ }`.
- Using `dict()` constructor.

```python
d1 = { }
d2 = {"a": 1, "b": 2}
d3 = dict(a = 1, b = 2)
d4 = dict([("a", 1), ("b", 2)])
```

## 3. Accessing Elements

- Using a key: `d["name"]`
- Using the `.get()` method (the safe way to avoid errors if a key doesn't exist).

```python
d = {"name": "Abhi", "age": 22, "city": "Pune"}
print(d["name"])             # Output: Abhi
print(d.get("age"))          # Output: 22
print(d.get("country", "Not Found"))  # Output: Not Found
```

## 4. Updating Dictionary

```python
d["age"] = 23          # update existing key
d["course"] = "Python" # add new key
print(d)
```

## 5. Deleting Elements

- `del`: Deletes a specific key-value pair.
- `pop()`: Removes a key and returns its value.
- `popitem()`: Removes the last inserted item.
- `clear()`: Removes all items from the dictionary.

```python
del d["city"]
age = d.pop("age")
item = d.popitem()
d.clear()
```

## 6. Looping in Dictionary

Iteration can be done using `.keys()`, `.values()`, or `.items()`.

```python
for k in d.keys():     print(k)
for v in d.values():   print(v)
for k, v in d.items(): print(k, "->", v)
```

`d.items()` yields tuples like `(key1, value1)`, `(key2, value2)`, etc.

## 7. Dictionary Methods

- `keys()`: returns all keys.
- `values()`: returns all values.
- `items()`: returns key-value pairs.
- `get(key)`: returns value for a key.
- `update(d)`: updates dictionary with another dictionary `d`.
- `pop(key)`: removes key and returns value.
- `popitem()`: removes last inserted item.
- `clear()`: removes all items.
- `copy()`: returns a copy of the dictionary.

## 8. Important Notes

- Keys must be unique.
- **Ordering:** Dictionaries were unordered before Python 3.7. From Python 3.7 onwards, they maintain insertion order.
- **Performance:** Access by key is very fast, with an average time complexity of O(1).
- Useful for quick lookups and mapping data.

## Example programs

**Count frequency of characters:**

```python
s = "abacaba"
freq = { }
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)  # Output: {'a': 4, 'b': 2, 'c': 1}
```

**Student marks (averaging values):**

```python
marks = {"Math": 95, "Eng": 88, "Sci": 90}
total = sum(marks.values())
avg = total / len(marks)
print("Average =", avg)
```

**Invert a dictionary (dictionary comprehension):**

```python
d = {"a": 1, "b": 2, "c": 3}
inv = {v: k for k, v in d.items()}
print(inv)  # Output: {1: 'a', 2: 'b', 3: 'c'}
```

---

[Index](index.md) | [← Prev](08-collections-in-python.md) | [Next →](10-file-handling-in-python.md)
