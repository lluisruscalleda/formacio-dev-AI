# Step 2. Configuration & Model Client

## config.py — Load settings safely

```python
from dataclasses import dataclass
import os

@dataclass
class Settings:
    api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    model: str = os.getenv("MODEL_NAME", "claude-sonnet-4-5")
    max_steps: int = int(os.getenv("MAX_STEPS", "6"))
    timeout_s: int = 30

settings = Settings()
if not settings.api_key:
    raise RuntimeError("Missing API key")
```

Keep secrets in **environment variables** — not source code.

## llm_client.py — One model gateway

```python
from anthropic import Anthropic
from .config import settings

client = Anthropic(api_key=settings.api_key)

def ask_model(messages, tools=None):
    return client.messages.create(
        model=settings.model,
        max_tokens=1200,
        messages=messages,
        tools=tools or []
    )
```

### Why one gateway?

Central place for **retries**, **timeout**, **logging**, **model changes**, and **cost tracking**.

---

[← Previous](01-project-structure-and-core-flow.md) | [Index](index.md) | [Next →](03-state-and-planning.md)
