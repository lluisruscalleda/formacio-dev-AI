# Step 9. Feed-Forward Network (MLP)

## Overview

- After the attention step, each token is passed through a **Feed-Forward Neural Network (FFN)** (or **MLP**).
- It consists of two linear layers with a non-linear activation function (e.g., **ReLU** or **GELU**).
- The FFN processes each token's representation individually and learns complex patterns.
- It helps transform and enrich the information captured by the attention layer.

## Key points

- Consists of two linear transformations with an activation function in between.
- Applied to each token independently.
- Increases the model's ability to learn complex patterns.
- Common activation functions: ReLU, GELU.

## Example

Input (token representation): `[0.2 | -0.1 | 0.5 | ...]`

Linear Layer 1 → Activation (ReLU/GELU) → Linear Layer 2

Output (transformed representation): `[0.6 | 0.1 | -0.3 | ...]`

---

[← Previous](08-multi-head-attention.md) | [Index](index.md) | [Next →](10-residual-connections-and-layer-normalization.md)
