# Step 11. Stacked Transformer Layers

## Overview

- A complete LLM consists of multiple **Transformer blocks** stacked on top of each other.
- Each layer takes the output of the previous layer and further refines the token representations.
- Lower layers learn simple patterns (e.g., grammar, syntax) and higher layers learn more complex patterns (e.g., reasoning, context, semantics).
- The number of layers can be small (e.g., 12) or very large (e.g., 70+ layers) depending on the model size.

## Key points

- Many Transformer layers are stacked (e.g., 12, 24, 70+).
- Each layer refines the token representations.
- Lower layers → basic features, higher layers → complex understanding.
- More layers generally improve the model's capability.

## Example

Input Tokens → Transformer Layer 1 → Transformer Layer 2 → Transformer Layer 3 → … → Transformer Layer N → Output Representation

---

[← Previous](10-residual-connections-and-layer-normalization.md) | [Index](index.md) | [Next →](12-pretraining-self-supervised-learning.md)
