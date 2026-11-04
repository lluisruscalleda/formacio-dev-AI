# Step 2. Smart file organizer

**Project 1/5 · Less mess, more focus**

## Purpose

Downloads and shared folders accumulate mixed file types. Manually sorting is slow and error-prone. A file organizer scans one directory and **moves** each file into subfolders by extension—Images, PDFs, Videos, Documents, Code—so you can find things quickly without deleting anything.

## What you will build

A command-line Python script that takes a target folder path, walks only **files** in that folder (not nested subfolders in this beginner version), creates category subdirectories as needed, and moves each file into the matching category based on its extension.

## Prerequisites

- Python 3.10+
- No extra packages (stdlib only)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
# no pip install required
```

## Course steps

### 1. Plan

- Input: path to a messy folder (use a **copy** or test folder first).
- Output: same folder containing subfolders `Images`, `PDFs`, `Videos`, `Documents`, `Code`, and optionally `Other`.
- Rule: match `file.suffix.lower()` against extension lists; skip directories and already-organized category folders.

### 2. Setup

Create `smart_file_organizer.py` in an empty test directory. Drop a few sample files with different extensions into that directory.

### 3. Core logic

- Define a `CATEGORIES` dict mapping folder names to extension lists.
- Use `pathlib.Path` for the target folder and `shutil.move` for relocations.
- Loop with `folder.iterdir()`; only process `path.is_file()`.

### 4. Run

```bash
python smart_file_organizer.py --folder /path/to/test-downloads
```

Confirm files land in the right subfolders.

### 5. Test

- Run on an empty folder (should do nothing harmful).
- Add a file with an unknown extension; ensure it goes to `Other` or stays put per your design.
- Run twice: second run should not re-move files already inside category folders if you exclude those names from scanning (recommended).

### 6. Extend

- Add categories (e.g. `Archives` for `.zip`, `.tar`).
- Log moves to a CSV instead of only printing.
- Optional: recurse into subfolders with a `--recursive` flag.

## Complete code

```python
#!/usr/bin/env python3
"""Move files in a folder into extension-based subfolders."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

CATEGORIES: dict[str, list[str]] = {
    "Images": [".jpg", ".jpeg", ".pn" + "g", ".gif", ".webp", ".bmp"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
    "Documents": [".doc", ".docx", ".txt", ".md", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".json", ".yaml", ".yml"],
}

CATEGORY_NAMES = set(CATEGORIES.keys()) | {"Other"}


def category_for(suffix: str) -> str:
    suffix = suffix.lower()
    for name, extensions in CATEGORIES.items():
        if suffix in extensions:
            return name
    return "Other"


def organize(folder: Path, dry_run: bool = False) -> int:
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a directory: {folder}")

    moved = 0
    for item in folder.iterdir():
        if not item.is_file():
            continue
        dest_name = category_for(item.suffix)
        dest_dir = folder / dest_name
        dest_path = dest_dir / item.name

        if dest_path == item:
            continue

        print(f"{'[dry-run] ' if dry_run else ''}{item.name} -> {dest_name}/")
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
        moved += 1
    return moved


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize files by extension.")
    parser.add_argument(
        "--folder",
        type=Path,
        default=Path("."),
        help="Folder to organize (default: current directory)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print moves without changing files",
    )
    args = parser.parse_args()
    count = organize(args.folder.resolve(), dry_run=args.dry_run)
    print(f"Done. {count} file(s) processed.")


if __name__ == "__main__":
    main()
```

## What you'll learn

- **File handling** — read directory listings and work with paths safely
- **`pathlib` / `os` and `shutil`** — create folders and move files
- **Loops and conditions** — branch on extension
- **Automation basics** — repeatable cleanup with one command
- **File extensions** — map suffixes to human-friendly groups

## Tips / extensions

- **Pro tip:** Try it on a test folder first, and customize the categories to fit your needs.
- Skip moving files that already live inside a category folder by ignoring entries whose parent name is in `CATEGORY_NAMES` when scanning deeper trees.
- On Windows, watch for path length limits with very deep trees.

## Takeaway

**Small scripts can make a big difference.** Organize today for a calmer tomorrow.

---

[Index](index.md) | [← Prev](01-overview-five-beginner-python-projects.md) | [Next →](03-qr-code-generator.md)
