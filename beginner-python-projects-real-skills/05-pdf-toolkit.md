# Step 5. PDF toolkit

**Project 4/5 · Merge, split, rotate, and extract PDF pages**

## Purpose

PDFs dominate reports, invoices, and handouts. Merging submissions, splitting chapters, rotating scanned pages, or pulling one page for email are everyday tasks. Python’s **pypdf** library handles these operations without a paid desktop tool.

## What you will build

A CLI-first **PDF toolkit** script with subcommands: **merge** (core lesson from the carousel), plus **split**, **rotate**, and **extract** as documented extensions using the same library. The slide UI showed merge with upload; your script accepts file paths on the command line.

## Prerequisites

- Python 3.10+

```bash
python -m venv .venv
source .venv/bin/activate
pip install pypdf
```

## Course steps

### 1. Plan

- **Merge:** ordered list of PDF paths → single output file.
- **Split:** one input → one file per page (or a page range).
- **Rotate:** adjust page orientation (90° steps).
- **Extract:** copy selected pages into a new PDF.

### 2. Setup

Create `pdf_toolkit.py` and gather two small sample PDFs for merge tests.

### 3. Core logic (merge)

- Use `PdfMerger`, `append` each file, `write` output, `close`.

### 4. Run

```bash
python pdf_toolkit.py merge report.pdf notes.pdf -o merged.pdf
```

Confirm page order and file size look reasonable.

### 5. Test

- Merge a single file (should still produce valid output).
- Missing path → clear error before writing partial output.
- Run split/rotate/extract subcommands on a copy of a test PDF.

### 6. Extend

- Add password-protected PDF handling (pypdf supports decryption with a password).
- Wrap merge in Streamlit with file upload widgets.

## Complete code

```python
#!/usr/bin/env python3
"""CLI PDF toolkit: merge, split, rotate, extract using pypdf."""

from __future__ import annotations

import argparse
from pathlib import Path

from pypdf import PdfMerger, PdfReader, PdfWriter


def merge_pdfs(file_list: list[Path], output_path: Path) -> None:
    merger = PdfMerger()
    for file in file_list:
        if not file.is_file():
            raise FileNotFoundError(file)
        merger.append(str(file))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    merger.write(str(output_path))
    merger.close()
    print(f"Merged {len(file_list)} file(s) into {output_path}")


def split_pdf(input_path: Path, output_dir: Path) -> None:
    reader = PdfReader(str(input_path))
    output_dir.mkdir(parents=True, exist_ok=True)
    for index, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        out = output_dir / f"{input_path.stem}_page_{index}.pdf"
        with out.open("wb") as fh:
            writer.write(fh)
    print(f"Wrote {len(reader.pages)} page file(s) to {output_dir}")


def rotate_pdf(input_path: Path, output_path: Path, degrees: int) -> None:
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    for page in reader.pages:
        page.rotate(degrees)
        writer.add_page(page)
    with output_path.open("wb") as fh:
        writer.write(fh)
    print(f"Rotated all pages by {degrees}° -> {output_path}")


def extract_pages(
    input_path: Path, output_path: Path, pages: list[int]
) -> None:
    """pages are 1-based page numbers."""
    reader = PdfReader(str(input_path))
    writer = PdfWriter()
    for num in pages:
        if num < 1 or num > len(reader.pages):
            raise ValueError(f"Page {num} out of range (1-{len(reader.pages)})")
        writer.add_page(reader.pages[num - 1])
    with output_path.open("wb") as fh:
        writer.write(fh)
    print(f"Extracted page(s) {pages} -> {output_path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="PDF merge, split, rotate, extract")
    sub = parser.add_subparsers(dest="command", required=True)

    merge_p = sub.add_parser("merge", help="Combine PDFs into one file")
    merge_p.add_argument("files", nargs="+", type=Path, help="PDF files in order")
    merge_p.add_argument("-o", "--output", type=Path, required=True)

    split_p = sub.add_parser("split", help="Split each page to its own PDF")
    split_p.add_argument("input", type=Path)
    split_p.add_argument(
        "-d", "--output-dir", type=Path, default=Path("split_pages")
    )

    rot_p = sub.add_parser("rotate", help="Rotate every page")
    rot_p.add_argument("input", type=Path)
    rot_p.add_argument("-o", "--output", type=Path, required=True)
    rot_p.add_argument(
        "--degrees", type=int, default=90, choices=[90, 180, 270]
    )

    ext_p = sub.add_parser("extract", help="Copy selected pages to a new PDF")
    ext_p.add_argument("input", type=Path)
    ext_p.add_argument("-o", "--output", type=Path, required=True)
    ext_p.add_argument(
        "--pages",
        type=int,
        nargs="+",
        required=True,
        help="1-based page numbers, e.g. --pages 1 3 5",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "merge":
        merge_pdfs(args.files, args.output)
    elif args.command == "split":
        split_pdf(args.input, args.output_dir)
    elif args.command == "rotate":
        rotate_pdf(args.input, args.output, args.degrees)
    elif args.command == "extract":
        extract_pages(args.input, args.output, args.pages)


if __name__ == "__main__":
    main()
```

Example extension commands:

```bash
python pdf_toolkit.py split report.pdf -d pages_out
python pdf_toolkit.py rotate scan.pdf -o scan_rotated.pdf --degrees 90
python pdf_toolkit.py extract report.pdf -o chapter1.pdf --pages 1 2 3
```

### Next: Streamlit UI (optional)

Upload multiple files in Streamlit, call `merge_pdfs` with temp paths, and offer a download button for `merged.pdf`—same pattern as the carousel mockup tabs for Merge / Split / Extract / Rotate.

## What you'll learn

- **File handling** — paths, outputs, and directories
- **Using libraries** — `pypdf` readers, writers, and merger
- **Working with PDFs** — page objects and rotation
- **Functions** — one operation per function, CLI wiring in `main`
- **Build useful tools** — composable subcommands

## Tips / extensions

- **Pro tip:** Start with one feature (merging), then add split, rotate, and extract step by step.
- **Practice. Build. Improve!**

## Takeaway

**Small project, big skills**—PDF chores that used to mean manual drag-and-drop become repeatable commands.

---

[Index](index.md) | [← Prev](04-typing-speed-tester.md) | [Next →](06-website-change-tracker.md)
