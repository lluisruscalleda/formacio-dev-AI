# Step 7. Query, Key and Value (Q, K, V)

## Overview

- In self-attention, each token is transformed into three vectors: **Query (Q)**, **Key (K)**, and **Value (V)**.
- **Query** is used to find which tokens are relevant (like a question).
- **Key** is used to match with the query to measure relevance.
- **Value** contains the actual information that will be aggregated to create the output.

## Key points

- Q, K and V are learned through linear transformations.
- Similarity between Query and Key is calculated using dot product.
- The Value vectors of relevant tokens are combined to create a contextual representation.

## Example

Sentence: "The bank was beside the river."

For the word "bank":

- **Query:** What is the meaning of this word?
- **Key:** Compare with other words (river, money, etc.) to find relevant context.
- **Value:** Take information from relevant words (like "river").

---

[← Previous](06-self-attention-mechanism.md) | [Index](index.md) | [Next →](08-multi-head-attention.md)
