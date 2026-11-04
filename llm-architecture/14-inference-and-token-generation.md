# Step 14. Inference and Token Generation

## Overview

- During inference, the trained model receives a user prompt and generates a response **one token at a time**.
- The model calculates the probability of the next token based on the input context.
- A decoding strategy (e.g., greedy, top-k, top-p) is used to select the next token from the probability distribution.
- This process repeats until the model generates a complete response or reaches a stop condition (e.g., max tokens or end-of-sequence token).

## Key points

- Takes a prompt and generates tokens sequentially.
- Uses probability distribution and decoding strategy.
- Common decoding methods: Greedy, Top-k, Top-p (nucleus), Beam search.
- Stops when a stop token or maximum length is reached.

## Example

User Prompt: "What is a data pipeline?"

LLM (calculates next token probability) → Next Token: "A" → "data" → "pipeline" → …

Generated Response: "A data pipeline is a series of processes..." 

---

[← Previous](13-fine-tuning-and-alignment.md) | [Index](index.md) | [Next →](15-end-to-end-workflow.md)
