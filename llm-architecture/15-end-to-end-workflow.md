# Step 15. End-to-End Workflow of an LLM

## Overview

- The complete workflow of an LLM includes **Input Processing, Tokenization, Embedding, Attention, Transformer Layers,** and **Next Token Prediction (Inference)**.
- This workflow helps the model understand the input, process the information, and generate a meaningful response.
- Post-processing (e.g., detokenization, safety filters) is applied before giving the final output to the user.
- The same model can be used for different tasks like Q&A, summarization, and code generation with the same workflow.

## Key points

- Input text is converted into tokens.
- Tokens are transformed into embeddings (vectors).
- Multiple transformer layers process the vectors using self-attention.
- The model predicts the next token repeatedly.
- The output tokens are converted back to text and filtered for safety.
- The same workflow is used for different tasks with minor variations (e.g., prompt, fine-tuning).

## Example

1. User Input: "Explain LLM in simple words"
2. Tokenization: Convert text to tokens
3. Embedding: Convert tokens to vectors
4. Transformer Layers: Process using attention and context
5. Next Token Prediction: Generate next token
6. Post-processing: Convert tokens to text and apply safety filters
7. Final Output: "LLM is a large language model that ..." 

## Exam tip

In interviews, always explain the end-to-end LLM flow in sequence: Input → Tokenization → Embedding → Transformer Layers → Next Token Prediction → Post-processing → Output.

---

[← Previous](14-inference-and-token-generation.md) | [Index](index.md)
