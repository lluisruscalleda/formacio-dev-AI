# Step 8. Multi-Head Attention

## Overview

- Instead of using a single attention mechanism, **multiple attention heads** are used in parallel.
- Each head learns to focus on different types of relationships in the text.
- The outputs of all heads are then combined to get a richer representation of the tokens.

## Key points

- Multiple heads capture different patterns (e.g. syntax, long-range dependencies, coreference).
- Helps the model understand the text from different perspectives.
- The outputs of all heads are concatenated and projected back to the original dimension.

## Example

Sentence: "The cat sat on the mat."

Different heads may focus on:

- **Head 1:** Subject–Verb relationship (cat → sat)
- **Head 2:** Object relationship (sat → mat)
- **Head 3:** Nearby words (local context)
- **Head 4:** Long-range dependencies

---

[← Previous](07-query-key-and-value.md) | [Index](index.md) | [Next →](09-feed-forward-network-mlp.md)
