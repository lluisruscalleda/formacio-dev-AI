# Step 4. Embeddings

## Overview

- Embeddings convert tokens into **numerical vectors** that the model can understand.
- Each token is represented as a dense vector of numbers (real-valued).
- Tokens with similar meaning have similar vectors in the embedding space.

## Key points

- Converts each token into a fixed-size vector.
- Captures the meaning and context of the token.
- Similar words have similar vectors (e.g., "king" and "queen").
- Learned during model training.

## Example

Token: "cat"

Embedding: `[0.12]` `[-0.34]` `[0.56]` `[...]` (768 dimensions)

---

[← Previous](03-tokenization.md) | [Index](index.md) | [Next →](05-positional-encoding.md)
