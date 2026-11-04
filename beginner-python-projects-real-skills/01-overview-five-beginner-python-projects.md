# Step 1. Overview — five beginner Python projects

## Purpose

Tutorial projects often stop at `print("Hello")`. These five mini-apps teach **real skills** you can reuse at home or at work: moving files safely, generating assets, measuring performance, handling documents, and watching the web. Each project is small enough to finish in an afternoon but complete enough to run from a terminal.

## What you will build

Over six steps (this overview plus five projects), you will create five standalone Python scripts. Every project follows the same rhythm: plan the behavior, install what you need, implement core logic, run and test, then extend. You do not need a web framework to succeed—CLI scripts come first; optional UI notes appear where the carousel showed Streamlit.

## Prerequisites

- **Python** 3.10 or newer
- A terminal and a text editor or IDE
- Basic comfort with variables, loops, and functions
- Per-project packages (installed in each step): standard library only for the file organizer and typing tester; `qrcode[pil]`, `pypdf`, `requests`, and `beautifulsoup4` for later steps

## Course steps

1. **Plan** — Read the project goal and sketch inputs, outputs, and edge cases (empty folder, wrong file type, first run vs repeat check).
2. **Setup** — Create a project folder and virtual environment; `pip install` only what that step lists.
3. **Core logic** — Implement the main algorithm in one script with a `main()` entry point.
4. **Run** — Execute from the terminal with sample data; confirm files move, images save, or hashes update as expected.
5. **Test** — Try a wrong path, empty input, or missing file; adjust error messages.
6. **Extend** — Apply the tips at the end of each step (custom categories, Wi-Fi QR payloads, PDF split, scheduled checks).

## The five projects

| # | Project | Real-world use | Main libraries |
|---|---------|----------------|----------------|
| 1 | Smart file organizer | Clean Downloads or project dumps | `pathlib`, `shutil` |
| 2 | QR code generator | Links, Wi-Fi, contact cards on paper or slides | `qrcode` |
| 3 | Typing speed tester | Practice copy typing; track WPM and accuracy | `time` |
| 4 | PDF toolkit | Combine reports; split, rotate, or extract pages | `pypdf` |
| 5 | Website change tracker | Job boards, prices, exam results | `requests`, `BeautifulSoup`, `hashlib` |

## Learning path

```mermaid
flowchart TB
  subgraph skills [Skills you stack]
    A[Files and automation]
    B[Third-party libraries]
    C[User input and metrics]
    D[Binary documents]
    E[HTTP and persistence]
  end
  P1[File organizer] --> A
  P2[QR generator] --> B
  P3[Typing tester] --> C
  P4[PDF toolkit] --> D
  P5[Change tracker] --> E
  A --> P2
  B --> P3
  C --> P4
  D --> P5
```

## What you'll learn

- Automate boring folder cleanup without deleting data blindly
- Install and use popular PyPI packages responsibly
- Measure elapsed time and derive simple statistics from strings
- Manipulate PDFs with clear, testable functions
- Fetch web pages, normalize text, and compare content fingerprints

## Tips / extensions

- Keep each script in its own folder with a `.venv` so dependencies do not clash.
- Copy the complete code from each step, run it unchanged once, then modify.
- After all five work, pick one and add logging, config files, or a minimal Streamlit wrapper.

## Takeaway

Small scripts that solve **your** messy folder or **your** watched URL build confidence faster than reading syntax alone. Finish one project before starting the next.

---

[Index](index.md) | [Next →](02-smart-file-organizer.md)
