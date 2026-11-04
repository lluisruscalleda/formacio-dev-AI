# Step 4. Typing speed tester

**Project 3/5 · Measure typing speed and accuracy**

## Purpose

Typing fluency affects daily work. A speed tester shows a fixed passage, times how long you take to retype it, and reports **words per minute (WPM)**, **accuracy**, **mistakes**, and **elapsed seconds**—the same metrics hiring tests and practice sites use.

## What you will build

An interactive terminal program: display target text, wait for Enter, start a timer on the typing prompt, compare your input to the reference, and print a results summary. The carousel UI mockup maps directly to these printed stats.

## Prerequisites

- Python 3.10+
- Standard library only (`time`)

## Course steps

### 1. Plan

- Fixed `REFERENCE_TEXT` string (you can swap samples later).
- Flow: ready prompt → start timer → read user input on one line.
- Metrics: WPM = `(word_count / seconds) * 60`; accuracy from character comparison.

### 2. Setup

Create `typing_speed_tester.py`.

### 3. Core logic

- Record `start_time` before input and `end_time` after.
- Count words with `len(text.split())`.
- Count mistakes by comparing characters with `zip`; add length difference.

### 4. Run

```bash
python typing_speed_tester.py
```

Type the shown sentence as accurately as you can.

### 5. Test

- Very fast submit (script uses a tiny minimum elapsed time to avoid division by zero).
- Type a shorter string than the reference (extra reference chars count as mistakes).
- Run multiple rounds and compare WPM.

### 6. Extend

- Load random quotes from a file.
- Add a countdown time limit.
- Append best WPM to `scores.txt`.

## Complete code

```python
#!/usr/bin/env python3
"""CLI typing speed and accuracy test."""

from __future__ import annotations

import time

REFERENCE_TEXT = (
    "Good habits lead to a brighter future. Keep learning, keep going!"
)


def count_mistakes(reference: str, typed: str) -> int:
    mistakes = sum(1 for a, b in zip(reference, typed) if a != b)
    mistakes += abs(len(reference) - len(typed))
    return mistakes


def accuracy_percent(reference: str, mistakes: int) -> float:
    if not reference:
        return 100.0
    correct = max(len(reference) - mistakes, 0)
    return (correct / len(reference)) * 100


def run_test(reference: str = REFERENCE_TEXT) -> None:
    print("Typing Speed Tester")
    print("-" * 40)
    print(reference)
    print("-" * 40)
    input("Press Enter when you're ready...")
    start = time.time()
    user_input = input("Type the text above, then press Enter:\n")
    elapsed = max(time.time() - start, 0.001)

    words = len(reference.split())
    wpm = (words / elapsed) * 60
    mistakes = count_mistakes(reference, user_input)
    accuracy = accuracy_percent(reference, mistakes)

    print()
    print(f"WPM: {wpm:.1f}")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"Mistakes: {mistakes}")
    print(f"Time taken: {elapsed:.1f} seconds")
    print("Great job! Keep practicing!")


def main() -> None:
    run_test()


if __name__ == "__main__":
    main()
```

## What you'll learn

- **Time module** — measure duration around user input
- **Strings** — compare expected vs typed text
- **Logic** — conditions and simple character loops via `zip`
- **Calculations** — WPM and accuracy percentages
- **Basic interactivity** — prompts and formatted output

## Tips / extensions

- Make it more fun with different text samples, a time limit, or a high-score file.
- **Practice today, type better tomorrow!**

## Takeaway

Measuring WPM and accuracy turns vague “I type fast” claims into numbers you can improve week over week.

---

[Index](index.md) | [← Prev](03-qr-code-generator.md) | [Next →](05-pdf-toolkit.md)
