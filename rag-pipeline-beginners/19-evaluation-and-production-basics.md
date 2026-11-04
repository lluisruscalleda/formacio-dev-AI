# Step 19. Evaluation & Production Basics

## Retrieval evaluation

- **Recall@K:** Was relevant evidence retrieved?
  - Fraction of all relevant documents that appear in top-K.
- **Precision@K:** How much retrieved content was relevant?
  - Fraction of top-K documents that are relevant.
- **MRR (Mean Reciprocal Rank):** How high was the first relevant result?
  - Average of the reciprocal rank of the first relevant document.

## Answer evaluation

- **Faithfulness:** Is the answer supported by the retrieved context?
- **Correctness:** Does the answer match the expected answer (ground truth)?
- **Relevance:** Does the answer actually address the question?
- **Citation accuracy:** Do the cited sources truly support the answer?

## Production checklist

**Operations:**

- **Latency:** Keep response time within acceptable limits.
- **Token cost:** Monitor and control LLM and embedding costs.
- **Caching:** Cache results (e.g., embeddings, retrieval, or full responses).
- **Document updates:** Keep the index in sync with source changes.

**Security and quality:**

- **Access control:** Enforce proper authentication and permissions.
- **PII protection:** Prevent sensitive data from being retrieved or exposed.
- **Prompt-injection defense:** Reduce risk from malicious content.
- **Monitoring and feedback:** Track quality, errors, and user feedback in production.

## Test dataset

| Question | Expected Source | Expected Answer |
| :--- | :--- | :--- |
| What is the refund policy? | policy_refund.pdf | 30-day refund window. |
| How do I reset my password? | help_account.md | Use the password reset link. |
| What are your business hours? | company_faq.md | We are open 9am–5pm (Mon–Fri). |

## Key takeaway

Evaluate retrieval and generation separately so you can locate the real failure.

---

[← Prev](18-improve-rag-results.md) | [Index](index.md) | [Next →](20-full-pipeline-recap.md)
