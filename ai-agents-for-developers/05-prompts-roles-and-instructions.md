# Step 5. Prompts, Roles and Instructions

- Prompts tell the agent what to do and how to behave.
- A well-structured prompt improves consistency and quality.
- Agents usually use multiple instruction layers.

**Key idea:** Good prompts help agents understand the task, follow the right behavior and produce better results.

## Prompt layers

| Layer | Purpose | Example |
| :--- | :--- | :--- |
| **System** | Overall role / rules for the agent. | "You are a bug triage agent." |
| **Developer** | App-specific behavior and additional instructions. | "Return steps in bullet points." |
| **User** | Actual request or task to be completed. | "Analyze this error log." |

## Good prompt structure

- Define role (who the agent is)
- Define goal (what it should achieve)
- Provide context (relevant details)
- Mention constraints (what to avoid / limits)
- Specify output format (structure of response)
- Add examples if needed (to guide the output)

## Sample system prompt

1. You are an API support agent.
2. Help developers debug REST API issues.
3. Use tools when needed.
4. Return: probable cause, checks, and next steps.
5. Do not invent missing facts.

## Bad vs better

| Bad prompt | Better prompt |
| :--- | :--- |
| "Help me fix this" | "Act as a backend support agent. Analyze the 500 error log and return likely cause + validation steps." |

## Key point

Clear instructions reduce hallucination and make agents more reliable.

---

[← Prev](04-how-an-ai-agent-works.md) | [Index](index.md) | [Next →](06-tools-in-ai-agents.md)
