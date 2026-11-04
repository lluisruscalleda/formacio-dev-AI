# Step 5. Positional Encoding

## Overview

- Positional encoding adds information about the **position (order)** of tokens in a sequence.
- It helps the model understand the meaning based on the **token order**.
- Without positional information, the model would treat all words as a bag of words (orderless).

## Key points

- Adds positional information to token embeddings.
- Helps capture the sequence and context.
- Different positions get different encoding values.
- Common methods: sinusoidal encoding or learned encoding.

## Example

Sentence 1: Dog [1] bites [2] man [3]

Sentence 2: Man [1] bites [2] dog [3]

Same words but different meaning because the **position** is different.

---

[← Previous](04-embeddings.md) | [Index](index.md) | [Next →](06-self-attention-mechanism.md)
