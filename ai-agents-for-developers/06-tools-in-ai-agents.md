# Step 6. Tools in AI Agents

- Tools let an agent interact with external systems.
- Without tools, an LLM can mostly only generate text.
- With tools, an agent can fetch live data and perform actions.

## Key point

Tools extend the capabilities of an AI agent beyond text generation by allowing it to interact with the real world.

## Common tool types

| Tool type | Use case | Example |
| :--- | :--- | :--- |
| **Search / retrieval** | Find knowledge from external sources or documents. | Search docs, wiki, knowledge base |
| **API tool** | Fetch live data from external APIs. | Weather, payments, tickets |
| **Database tool** | Query records from a database. | SQL query, order lookup |
| **Code / calculator** | Compute, execute code or perform calculations. | Math operations, regex, code sandbox |
| **Action tool** | Trigger actions or workflows. | Send email, create Jira ticket |

## Tool calling flow

```
User Request → Agent (LLM) → Select Tool → Tool Input → External System (API / DB / etc.) → Tool Result → Final Response
```

## Practical example

**Tool execution**

- **Tool:** `get_order_status(orderId)`
- **Input:** `10245`
- **Output:**

```json
{
  "status": "FAILED",
  "reason": "Payment timeout"
}
```

**Agent's final response:** "Order 10245 failed due to payment timeout."

## When should an agent use a tool?

- When answer needs fresh or real data.
- When action must be performed.
- When calculation / lookup is required.
- When user asks for system-specific information.

## Note

Tool quality matters — clear inputs, reliable outputs, and safe permissions are essential.

---

[← Prev](05-prompts-roles-and-instructions.md) | [Index](index.md) | [Next →](07-planning-and-task-decomposition.md)
