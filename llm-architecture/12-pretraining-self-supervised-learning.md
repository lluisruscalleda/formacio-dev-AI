# Step 12. Pretraining (Self-Supervised Learning)

## Overview

- In pretraining, the model learns from a massive amount of text data **without human labels**.
- The model is trained to predict the **next token** in a sequence (**next token prediction**).
- It learns general knowledge, language patterns, facts, reasoning ability, and world understanding.
- This is called self-supervised learning because the training data itself provides the supervision (the next token is the label).

## Key points

- Learns from large unlabeled text data (books, websites, code, etc.).
- Objective: predict the next token.
- Helps the model understand language, facts, and general knowledge.
- Builds a strong foundation for later fine-tuning and instruction following.

## Example

Input sequence: "Python is a programming _____"

Predicted next token: "language" 

---

[← Previous](11-stacked-transformer-layers.md) | [Index](index.md) | [Next →](13-fine-tuning-and-alignment.md)
