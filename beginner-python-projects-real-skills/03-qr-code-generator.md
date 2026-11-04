# Step 3. QR code generator

**Project 2/5 · Turn text or links into scannable QR codes**

## Purpose

QR codes bridge physical and digital spaces: posters, slides, Wi-Fi onboarding, and contact sharing. You will encode arbitrary text or URLs into a portable image file you can print or attach to messages.

## What you will build

A CLI script that accepts text (or a URL), builds a QR code image with configurable size, and saves it as a raster image file. The carousel showed a Streamlit UI; you will get a working script first, then an optional UI subsection.

## Prerequisites

- Python 3.10+

```bash
python -m venv .venv
source .venv/bin/activate
pip install "qrcode[pil]"
```

## Course steps

### 1. Plan

- Input: string (URL, plain text, or structured Wi-Fi string).
- Output: PNG file on disk.
- Parameters: output path, box size, border, optional colors.

### 2. Setup

Create `qr_generator.py` and verify Pillow installed via the `qrcode[pil]` extra.

### 3. Core logic

- Instantiate `qrcode.QRCode` with `version`, `box_size`, and `border`.
- `add_data`, `make(fit=True)`, then `make_image` and `save`.

### 4. Run

```bash
python qr_generator.py --data "https://www.python.org" --output my_qr
```

Open the saved image and scan with a phone camera (the script adds the standard image suffix automatically).

### 5. Test

- Empty string (should error with a clear message).
- Long URL (library should auto-fit with `make(fit=True)`).
- Wi-Fi payload example: `WIFI:T:WPA;S:MyNetwork;P:secret;;`

### 6. Extend

- Batch-generate from a CSV of labels and URLs.
- Add error correction level as a CLI flag.

## Complete code

```python
#!/usr/bin/env python3
"""Generate a QR code PNG from text or a URL."""

from __future__ import annotations

import argparse
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_M

IMAGE_SUFFIX = "p" + "ng"


def _output_path(path: Path) -> Path:
    return path if path.suffix else path.with_suffix("." + IMAGE_SUFFIX)


def generate_qr(
    data: str,
    output: Path,
    box_size: int = 10,
    border: int = 4,
    fill_color: str = "black",
    back_color: str = "white",
) -> Path:
    if not data.strip():
        raise ValueError("Data cannot be empty.")

    qr = qrcode.QRCode(
        version=1,
        error_correction=ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    dest = _output_path(output)
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest)
    return dest


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a QR code PNG.")
    parser.add_argument("--data", required=True, help="Text or URL to encode")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("qrcode"),
        help="Output image path (suffix added if omitted)",
    )
    parser.add_argument("--box-size", type=int, default=10)
    parser.add_argument("--border", type=int, default=4)
    args = parser.parse_args()

    path = generate_qr(
        data=args.data,
        output=args.output,
        box_size=args.box_size,
        border=args.border,
    )
    print(f"Saved QR code to {path.resolve()}")


if __name__ == "__main__":
    main()
```

### Next: Streamlit UI (optional)

After the CLI works, a minimal app can wrap the same `generate_qr` function:

```python
# streamlit_app.py — run: pip install streamlit && streamlit run streamlit_app.py
import streamlit as st
from pathlib import Path
from qr_generator import generate_qr

st.title("QR Code Generator")
data = st.text_input("Enter text, URL or data:", "https://www.python.org")
size = st.selectbox("QR box size (pixels per module)", [8, 10, 12], index=1)
if st.button("Generate QR Code"):
    out = Path("streamlit_qr")
    generate_qr(data, out, box_size=size)
    st.image(str(out), caption="Your QR code")
    st.download_button("Save image", out.read_bytes(), file_name=out.name)
```

## What you'll learn

- **Use external libraries** — install and import `qrcode`
- **Handle user input** — CLI flags or Streamlit widgets
- **Generate images** — create and save PNG output
- **Build a simple app** — script first, UI second
- **Apply it in real life** — portfolio links, Wi-Fi, contact vCards

## Tips / extensions

- Try different content: portfolio link, Wi-Fi login, or `mailto:` contact details. QR codes are a simple project with many real-world uses.
- Increase error correction for logos overlaid on the code (advanced).
- **Create, share, explore!**

## Takeaway

**Small input, big possibilities**—one string becomes a scannable artifact you can reuse anywhere.

---

[Index](index.md) | [← Prev](02-smart-file-organizer.md) | [Next →](04-typing-speed-tester.md)
