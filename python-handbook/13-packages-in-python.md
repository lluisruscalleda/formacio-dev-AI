# Step 13. Packages in Python

Packages are collections of modules in a directory hierarchy.

## 1. What is a Package?

- A package is a way of organizing related modules in a directory.
- It contains a special file called `__init__.py`.
- Packages help in code reusability and scalability.

**Example package structure:**

```text
mypackage/
├── __init__.py
├── math_utils.py
└── string_utils.py
main.py
```

`mypackage` is a package. It contains modules.

## 2. Creating a Package

1. Create a folder with the package name.
2. Inside it, add a file named `__init__.py` (can be empty).
3. Add your module files in the same folder.

```bash
mkdir mypackage
cd mypackage
touch __init__.py      # create empty file
touch math_utils.py
touch string_utils.py
```

## 3. Importing from a Package

We can import modules or specific items from a package.

**(a) Import Module:**

```python
from mypackage import math_utils
result = math_utils.add(5, 3)
print(result)
```

**(b) Import Specific Item:**

```python
from mypackage.math_utils import add
result = add(5, 3)
print(result)
```

## Tip

Always use dot (.) operator to access modules and functions.

## 4. The `__init__.py` File

- This file is executed when the package is imported.
- We can use it to initialize the package.
- It can also contain package-level variables or import statements.

**Example (`__init__.py` content):**

```python
print("Initializing mypackage...")
__version__ = "1.0.0"
from .math_utils import add
```

Executed when package is imported.

## 5. Relative vs Absolute Import

| Feature | Absolute Import | Relative Import |
| :--- | :--- | :--- |
| **Example** | `from mypackage import math_utils` | `from . import math_utils` |
| **Origin** | Starts from top-level package. | Starts from current package. |
| **Usage** | Works clearly and is preferred. | Used inside packages. |

Use absolute imports in main programs. Relative imports are useful inside packages.

## 6. Built-in / Standard Packages

Python comes with many built-in packages in the standard library. Some useful ones:

- `math`: Mathematical functions
- `random`: Generate random numbers
- `datetime`: Work with date & time
- `os`: Operating system interaction
- `sys`: System-specific parameters
- `json`: Work with JSON data

No need to install these, they are ready to use!

## 7. Installing External Packages

- External packages are not included in Python.
- Install using `pip`.

```bash
pip install package_name          # install latest version
pip install package_name==1.2.0     # specific version
```

Examples:

```bash
pip install requests
pip install numpy==1.24.0
```

Install from Python Package Index (PyPI).

## 8. Listing Installed Packages

See all installed packages using pip.

```bash
pip list    # list installed packages
pip freeze  # list with versions
```

Uninstall a package:

```bash
pip uninstall package_name
```

## Key point

Organize your code with packages — it makes your projects scalable and easy to maintain.

---

[Index](index.md) | [← Prev](12-modules-in-python.md) | [Next →](14-virtual-environments-in-python.md)
