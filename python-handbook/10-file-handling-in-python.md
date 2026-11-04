# Step 10. File Handling in Python

Files help us store data permanently.

## 1. Opening a File

**Syntax:** `open(filename, mode)`

| Mode | Description | Details |
| :--- | :--- | :--- |
| `'r'` | Read (default) | file must exist |
| `'w'` | Write | creates new file or truncates existing |
| `'a'` | Append | adds data at end |
| `'x'` | Create | creates file, fails if exists |
| `'b'` | Binary mode | used with r, w, a |
| `'t'` | Text mode (default) | used with r, w, a |

## 2. Reading from a File

- `read()`: reads entire file
- `readline()`: reads one line
- `readlines()`: reads all lines into a list

```python
f = open("hello.txt", "r")
content = f.read()  # entire file
print(content)
f.close()
```

## Tip

Don't forget to close the file using `close()` method!

## 3. Writing to a File

- `write()`: writes a string to file
- `writelines()`: writes a list of lines

```python
f = open("hello.txt", "w")
f.write("Hello Python!\n")
f.write("File handling is easy.")
f.close()
```

## 4. Appending to a File

Adds new data at the end without deleting existing data.

```python
f = open("hello.txt", "a")
f.write("\nThis line is appended.")
f.close()
```

## 5. Reading Lines

- `readline()` reads one line at a time.
- `readlines()` reads all lines and returns a list.

```python
f = open("hello.txt", "r")
line1 = f.readline()
line2 = f.readline()
all_lines = f.readlines()
f.close()
```

## 6. Using with Statement (Best Practice)

Automatically closes the file. Cleaner and safer.

```python
with open("hello.txt", "r") as f:
    content = f.read()
    print(content)
```

## Remember

File closes itself after block ends.

## 7. File Methods Summary

| Method | Purpose | Used For |
| :--- | :--- | :--- |
| `read()` | Read entire file | Small files |
| `readline()` | Read one line | Line by line reading |
| `readlines()` | Read all lines into list | Process all lines |
| `write()` | Write string to file | Overwrite (with 'w') |
| `writelines()` | Write list of lines | Write multiple lines |
| `close()` | Close the file | Free system resources |

## Example program

```python
# Create, write and read file
with open("demo.txt", "w") as f:
    f.write("Python is awesome!\n")
    f.write("File handling rocks!")

# Read the file
with open("demo.txt", "r") as f:
    for line in f:
        print(line.strip())
```

## Key point

Practice file handling daily — it is essential for working with real data!

---

[Index](index.md) | [← Prev](09-dictionary-in-python.md) | [Next →](11-exception-handling-in-python.md)
