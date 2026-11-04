# Step 3. State & Planning

## state.py — Shared agent state

```python
from dataclasses import dataclass, field
from typing import Any

@dataclass
class AgentState:
    query: str
    messages: list[dict] = field(default_factory=list)
    plan: list[str] = field(default_factory=list)
    observations: list[Any] = field(default_factory=list)
    step: int = 0
    done: bool = False
```

Agent loop shape:

```
query → plan → action → observation → answer
```

## planner.py — Convert goal into steps

```python
from .llm_client import ask_model

def create_plan(state: AgentState) -> list[str]:
    prompt = f"""
        Goal: {state.query}
        Return 3-5 short executable steps.
        Use tools only when required.
    """

    response = ask_model([
        {"role": "user", "content": prompt}
    ])
    return parse_steps(response)
```

1. **State prevents hidden data flow.**
2. **Plans must be short, observable and revisable.**
3. **Never execute raw model text directly.**

## Key takeaway

The **planner** suggests steps; **policy and code** decide what may run.

---

[← Previous](02-configuration-and-model-client.md) | [Index](index.md) | [Next →](04-tools-and-safe-execution.md)
