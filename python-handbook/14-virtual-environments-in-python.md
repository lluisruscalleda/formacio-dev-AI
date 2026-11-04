# Step 14. Virtual Environments in Python

Virtual environments keep projects independent and dependency conflicts away!

## 1. What is a Virtual Environment?

- A virtual environment (venv) is an isolated Python environment.
- It has its own Python interpreter and packages.
- Helps avoid dependency conflicts between projects.
- Keeps global Python installation clean.

## Tip

Think of it as a separate workspace for your project.

## 2. Why Use Virtual Environments?

- Different projects may need different versions of the same package.
- Prevents "it works on my machine" problems.
- Easy to share project requirements.
- Keeps system Python clean & safe.
- Good practice for professional development.

## 3. Creating a Virtual Environment

- Python comes with built-in `venv` module.
- Create a new virtual environment using:

**Windows**

```bash
python -m venv myenv
```

**macOS / Linux**

```bash
python3 -m venv myenv
```

This creates a folder `myenv` with its own Python and packages.

## 4. Activating the Virtual Environment

Activate it before using.

**Windows (Command Prompt)**

```cmd
myenv\Scripts\activate
```

**macOS / Linux (Terminal)**

```bash
source myenv/bin/activate
```

## Remember

After activation, your prompt will look like:

`(myenv) C:\Users\Abhi>` or `(myenv) abhi@mac`

## 5. Deactivating the Environment

When done, deactivate it:

```bash
deactivate
```

Works on all platforms.

## 6. Installing Packages in the Environment

All packages installed now will be inside this environment. Use `pip` as usual.

```bash
pip install numpy
pip install requests
```

Installed only in this virtual environment.

## 7. Viewing Installed Packages

List all packages in the current environment.

```bash
pip list
```

Shows all installed packages.

Or with details:

```bash
pip freeze
```

Shows exact versions. Useful for sharing.

## 8. Saving Dependencies

Save installed packages to a requirements file.

```bash
pip freeze > requirements.txt
```

Creates a file with all packages and versions.

## 9. Installing from Requirements File

Recreate the same environment on another machine.

```bash
pip install -r requirements.txt
```

Installs all packages listed in the file.

## 10. Best Practices

- Always use virtual environments for projects.
- Don't install packages globally.
- Add `.venv/` or `myenv/` to `.gitignore`.
- Share `requirements.txt`, not the environment folder.
- Keep dependencies updated regularly.

Virtual environments = Clean Code + Happy Projects! Small step now, big save later!

---

[Index](index.md) | [← Prev](13-packages-in-python.md) | [Next →](15-summary-and-final-notes.md)
