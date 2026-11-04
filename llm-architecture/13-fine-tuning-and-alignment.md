# Step 13. Fine-Tuning and Alignment

## Overview

- After pretraining, the model can be further trained on specific datasets to make it more **useful, safe** and **aligned** with human preferences.
- Fine-tuning helps the model perform better on **specific tasks** such as chatbot conversations, code generation, or domain-specific knowledge.
- Alignment techniques (e.g., **instruction fine-tuning, RLHF**) help the model follow instructions, provide helpful and safe responses, and reduce harmful or biased outputs.

## Key points

- Adapts pretrained model to specific tasks and domains.
- Improves response quality, safety, and helpfulness.
- Common methods: Supervised fine-tuning, RLHF, Preference Optimization (DPO, PPO).
- Used to make the model follow instructions and reduce bias.

## Example

Task: Make the model answer questions in a clear and helpful way.

Process: Fine-tune on instruction-style data and use human feedback.

Input (user): "Explain PySpark in simple words."

Output (after fine-tuning): "PySpark is a distributed data processing framework for large-scale data using Python." 

---

[← Previous](12-pretraining-self-supervised-learning.md) | [Index](index.md) | [Next →](14-inference-and-token-generation.md)
