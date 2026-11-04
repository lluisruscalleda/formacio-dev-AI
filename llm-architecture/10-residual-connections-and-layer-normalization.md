# Step 10. Residual Connections and Layer Normalization

## Overview

- Residual connections (also called **skip connections**) add the input of a layer to its output.
- It helps in better information flow and prevents the vanishing gradient problem in deep models.
- Layer Normalization (**LayerNorm**) normalizes the token representations to stabilize training and improve performance.
- These two components are used together in each Transformer block (around attention and FFN).

## Key points

- Residual connection: Output = Input + LayerOutput
- Helps in training very deep networks.
- Layer Normalization normalizes activations for stability.
- Used after attention and after feed-forward network.
- Improves convergence and model performance.

## Example

Input (X) → Layer (Attention or FFN) ──┐
         └──────── Residual Connection ──────── (+) → LayerNorm → Output

---

[← Previous](09-feed-forward-network-mlp.md) | [Index](index.md) | [Next →](11-stacked-transformer-layers.md)
