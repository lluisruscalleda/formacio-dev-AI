# Step 9. Testing, Evaluation & Run

## test_tools.py — Deterministic unit test

```python
def test_weather_tool():
    result = get_weather("Delhi")
    assert result["city"] == "Delhi"
    assert "temp_c" in result
```

## test_agent.py — Stub the model

```python
def test_agent_stops_on_final_answer(monkeypatch):
    fake = FakeResponse(
        text="Task complete",
        stop_reason="end_turn"
    )
    monkeypatch.setattr(
        "agent_app.agent.ask_model",
        lambda *args, **kwargs: fake
    )
    assert run_agent("Say done") == "Task complete"
```

## Evaluate more than accuracy

| Metric / question | |
|-------------------|---|
| **task success** | Was the goal completed? |
| **tool accuracy** | Was the correct tool used? |
| **grounding** | Is the answer supported? |
| **safety** | Was risky action blocked? |
| **latency** | How long did it take? |
| **cost** | How many tokens/tools? |

## Run the project

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="..."
python main.py
pytest -q
```

## Build order

1. deterministic tools
2. model gateway
3. bounded agent loop
4. tests and traces
5. memory and RAG

- Start simple.
- Measure every step.
- Grant the minimum permission.

---

[← Previous](08-api-entry-point.md) | [Index](index.md)
