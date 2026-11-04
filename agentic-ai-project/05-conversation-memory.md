# Step 5. Conversation Memory

## memory.py — Bounded session memory

```python
from collections import deque
from typing import List

class Memory:
    def __init__(self, limit: int = 12):
        self.items = deque(maxlen=limit)

    def add(self, role: str, content: str):
        self.items.append({
            "role": role,
            "content": content
        })

    def messages(self) -> List[dict]:
        return list(self.items)

    def clear(self):
        self.items.clear()
```

**Usage:**

```python
memory = Memory(limit=12)

memory.add("user", "Book a meeting tomorrow")
memory.add("assistant", "What time works?")
```

## What should be remembered?

| Keep | Avoid |
|------|--------|
| User preferences | Passwords / API keys |
| Task decisions | Raw private data |
| Short summaries | Entire long chats |
| Tool results needed later | Duplicate observations |

## Memory flow in an agent

```
Recent messages → Summarize old context → Store useful facts → Build next prompt
```

## Notes

- Conversation memory is not the same as model training.
- Implement retention and deletion rules.
- Focus on retrieving only relevant memories.

## Key takeaway

Good memory is **selective, scoped and disposable**.

---

[← Previous](04-tools-and-safe-execution.md) | [Index](index.md) | [Next →](06-rag-own-data.md)
