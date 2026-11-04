# Step 6. Website change tracker

**Project 5/5 · Get alerts when a webpage changes**

## Purpose

Important information on the web changes without notice: job postings, prices, exam results, release notes. Checking manually is tedious. A change tracker fetches a page, normalizes its text, hashes the content, and compares the hash to the last run—so you only act when something actually changed.

## What you will build

A script that takes a URL, computes an MD5 hash of visible text, stores it in `hash.txt`, and prints whether the page changed since the previous check. First run seeds the baseline; later runs report **Change detected!** or **No change.**

## Prerequisites

- Python 3.10+

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests beautifulsoup4
```

## Course steps

### 1. Plan

- Fetch HTML with a browser-like `User-Agent` header.
- Parse with BeautifulSoup; use `get_text()` for a stable-ish fingerprint (advanced sites may need selectors).
- Persist hash in `hash.txt` beside the script or in a configurable path.
- Compare `new_hash != old_hash` after the first run.

### 2. Setup

Create `website_change_tracker.py` and pick a stable public page for testing (e.g. a documentation page that rarely changes).

### 3. Core logic

- `get_page_hash(url)` returns hex digest.
- Load old hash from file; on missing file, save and exit as first check.

### 4. Run

```bash
python website_change_tracker.py --url "https://example.com"
```

Run twice; second run should report no change.

### 5. Test

- Delete `hash.txt` to simulate first check.
- Invalid URL or network failure: catch `requests` errors and print a helpful message.
- Change URL between runs to confirm detection logic.

### 6. Extend

- **Scheduling:** run every N hours with cron (Linux/macOS) or Task Scheduler (Windows), e.g. `0 */6 * * * /path/to/python /path/to/website_change_tracker.py --url ...`
- **Notifications:** send email or desktop toast when `Change detected!` prints.
- Narrow scraping to a CSS selector if navigation noise causes false positives.

## Complete code

```python
#!/usr/bin/env python3
"""Detect webpage content changes via text hash stored in hash.txt."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import requests
from bs4 import BeautifulSoup

DEFAULT_HASH_FILE = Path("hash.txt")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ChangeTracker/1.0)"}


def get_page_hash(url: str, timeout: float = 30.0) -> str:
    response = requests.get(url, headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.get_text(separator=" ", strip=True)
    return hashlib.md5(content.encode("utf-8")).hexdigest()


def load_hash(path: Path) -> str | None:
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8").strip()


def save_hash(path: Path, value: str) -> None:
    path.write_text(value, encoding="utf-8")


def check_url(url: str, hash_file: Path) -> int:
    """Return 0 if no change, 1 if change detected, 2 if first baseline saved."""
    new_hash = get_page_hash(url)
    old_hash = load_hash(hash_file)

    if old_hash is None:
        save_hash(hash_file, new_hash)
        print("First check! Saving current hash.")
        return 2

    if new_hash != old_hash:
        print("Change detected! The page content has been updated.")
        save_hash(hash_file, new_hash)
        return 1

    print("No change. Content is the same.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Track changes on a webpage.")
    parser.add_argument(
        "--url",
        required=True,
        help="Page URL to monitor",
    )
    parser.add_argument(
        "--hash-file",
        type=Path,
        default=DEFAULT_HASH_FILE,
        help="File storing the last content hash",
    )
    args = parser.parse_args()

    try:
        check_url(args.url, args.hash_file)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
```

## What you'll learn

- **HTTP requests** — fetch pages with `requests` and headers
- **Web scraping basics** — parse HTML and extract text with BeautifulSoup
- **Hashing** — fingerprint content with `hashlib`
- **Automation** — run on a schedule once the script is reliable
- **Notifications** — hook prints into email or alerts (extension)

## Tips / extensions

- Start with a simple page, run manually, then add scheduling and notifications once it works.
- Respect `robots.txt` and site terms; prefer official APIs when available.
- **Small projects lead to big skills!**

## Takeaway

You turned a repetitive browser refresh into a **repeatable check**—the same pattern underlies production monitors, just with richer parsing and alerting.

---

[Index](index.md) | [← Prev](05-pdf-toolkit.md)
