# Understand LLM Architecture — 15 Steps

Formacio study document · Flow: **Input → Tokenization → Embeddings → Transformer → Output**

This documentation follows the «Understand LLM Architecture in 15 Steps» carousel: main bullets, key points, examples, and exam tips as on the slides.

## High-level flow

```mermaid
flowchart LR
  IN[Input text] --> TOK[Tokenization]
  TOK --> EMB[Embeddings]
  EMB --> PE[Positional encoding]
  PE --> TR[Transformer layers]
  TR --> OUT[Output tokens]
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [What is LLM?](01-what-is-llm.md) | AI model trained on massive text using the Transformer architecture |
| 2 | [Purpose of LLM](02-purpose-of-llm.md) | Understand, generate text, and follow instructions from user prompts |
| 3 | [Tokenization](03-tokenization.md) | Split text into tokens (words, subwords, symbols) for the model |
| 4 | [Embeddings](04-embeddings.md) | Map each token to a dense numerical vector (meaning in vector space) |
| 5 | [Positional Encoding](05-positional-encoding.md) | Encode token order so sequence meaning is preserved |
| 6 | [Self-Attention Mechanism](06-self-attention-mechanism.md) | Weight relationships between all tokens in the sequence |
| 7 | [Query, Key and Value (Q, K, V)](07-query-key-and-value.md) | Q/K/V vectors for relevance matching and aggregation |
| 8 | [Multi-Head Attention](08-multi-head-attention.md) | Parallel attention heads for different linguistic patterns |
| 9 | [Feed-Forward Network (MLP)](09-feed-forward-network-mlp.md) | Per-token two-layer MLP after attention (ReLU/GELU) |
| 10 | [Residual Connections and Layer Normalization](10-residual-connections-and-layer-normalization.md) | Skip connections plus LayerNorm for stable deep training |
| 11 | [Stacked Transformer Layers](11-stacked-transformer-layers.md) | Many Transformer blocks; shallow vs deep representations |
| 12 | [Pretraining (Self-Supervised Learning)](12-pretraining-self-supervised-learning.md) | Next-token prediction on large unlabeled corpora |
| 13 | [Fine-Tuning and Alignment](13-fine-tuning-and-alignment.md) | SFT, RLHF, and preference optimization for safe, useful chat |
| 14 | [Inference and Token Generation](14-inference-and-token-generation.md) | Autoregressive decoding (greedy, top-k, top-p, beam) |
| 15 | [End-to-End Workflow of an LLM](15-end-to-end-workflow.md) | Input through tokenization, layers, generation, post-processing |
