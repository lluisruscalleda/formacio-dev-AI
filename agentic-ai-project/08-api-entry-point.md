# Step 8. API Entry Point

## api.py — Expose the agent

```python
from fastapi import FastAPI
from pydantic import BaseModel
from .agent import run_agent

app = FastAPI(title="Agentic AI API")

class AskRequest(BaseModel):
    query: str

class AskResponse(BaseModel):
    answer: str

@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    answer = run_agent(request.query)
    return AskResponse(answer=answer)

@app.get("/health")
def health():
    return {"status": "ok"}
```

## main.py — Start locally

```python
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "src.agent_app.api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
```

## Request flow

```
POST /ask → Validate input (Pydantic) → Run agent → Return answer
```

## Example

**Request:** `{"query": "What is the weather in Delhi?"}`

**Response:** `{"answer": "Delhi is currently 28°C."}`

## Production checklist

- Authentication
- Rate limit
- Request ID
- CORS policy
- Safe error messages

## Key takeaway

Keep **transport logic thin**; the agent remains testable outside the API.

---

[← Previous](07-agent-loop.md) | [Index](index.md) | [Next →](09-testing-evaluation-and-run.md)
