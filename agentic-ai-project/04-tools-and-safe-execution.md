# Step 4. Tools & Safe Execution

## tools.py — Define allowed actions

```python
from typing import Callable

def get_weather(city: str) -> dict:
    return {"city": city, "temp_c": 28}

TOOL_REGISTRY: dict[str, Callable] = {
    "get_weather": get_weather
}

TOOL_SCHEMAS = [{
    "name": "get_weather",
    "description": "Get current weather by city",
    "input_schema": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"]
    }
}]
```

## executor.py — Validate before running

```python
def execute_tool(name: str, args: dict):
    if name not in TOOL_REGISTRY:
        raise ValueError("Tool not allowed")
    if not isinstance(args, dict):
        raise TypeError("Arguments must be an object")
    return TOOL_REGISTRY[name](**args)
```

## Safety checklist

- allow-list tools
- validate arguments
- set timeout
- redact secrets
- require approval for risky actions

## Key takeaway

The **model chooses** a tool; **trusted application code** executes it.

---

[← Previous](03-state-and-planning.md) | [Index](index.md) | [Next →](05-conversation-memory.md)
