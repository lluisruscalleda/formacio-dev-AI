# Step 6. Self-Attention Mechanism

## Overview

- Self-attention helps the model understand which tokens are important to each other in the **same sentence**.
- It assigns higher attention weight to relevant tokens and lower weight to less relevant tokens.
- This allows the model to capture long-range dependencies (even words far apart).

## Key points

- Each token looks at all other tokens in the sentence.
- Computes similarity between tokens.
- Assigns attention weights to important tokens.
- Helps understand context and relationships between words.

## Example

Sentence: "The bank was beside the river."

The word "bank" attends more to the word "river" to understand it means **river bank** (not a financial bank).

---

[← Previous](05-positional-encoding.md) | [Index](index.md) | [Next →](07-query-key-and-value.md)
