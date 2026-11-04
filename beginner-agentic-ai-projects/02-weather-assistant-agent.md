# Step 2. Weather assistant agent

**Project 1 • Learn tool calling**

## What it does

- Understands a weather question
- Extracts the city
- Calls a live weather API
- Gives useful advice

## Example question

> Should I carry an umbrella in Delhi?

## Workflow

```mermaid
flowchart LR
  Q[User question] --> E[Extract city]
  E --> W[Weather API]
  W --> A[Advice]
```

## Core code (simplified)

```python
def weather_agent(question):
    city = extract_city(question)
    weather = get_weather(city)

    return create_advice(
        question, weather
    )
```

## Tools / stack

- Python
- Weather API
- LLM

## You learn

- Tool calling
- Real-time data
- Structured results

## Key takeaway

The agent does not guess the weather—it calls a tool.

---

[← Previous](01-top-5-beginner-agentic-ai-projects.md) | [Index](index.md) | [Next →](03-pdf-question-answer-agent.md)
