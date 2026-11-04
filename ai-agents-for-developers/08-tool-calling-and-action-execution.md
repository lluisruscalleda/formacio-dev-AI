# Step 8. Tool Calling and Action Execution

- Tools allow agents to access external systems like files, databases, APIs, and development tools.
- Without tools, an LLM can only generate text and cannot interact with the real world.
- Tools help agents fetch data, run commands and take real actions on your behalf.

## Key point

Tool calling gives LLMs the ability to go beyond text generation and actually interact with external systems.

## Tool calling flow

1. **User request** (natural language)
2. **Agent** (LLM + tools)
3. **Select tool** (based on request)
4. **Arguments** (parsed from intent)
5. **External tool / API** (execute action)
6. **Result** (data / output)
7. **Agent response** (final answer)

## Common tools for dev agents

| Tool | Purpose | Example |
| :--- | :--- | :--- |
| `file_reader` | Read files and code from the project. | Open and read `service.py` |
| `shell_runner` | Execute shell commands in the development environment. | Run `pytest -q` |
| `search_docs` | Search documentation (internal or external). | Find API usage for FastAPI or Spring Boot |
| `git_tool` | Inspect and interact with git repository. | Show diff, list branches, or create a commit |

## Example tool schema

```json
{
  "name": "run_tests",
  "description": "Run unit tests for a specific module",
  "args": {
    "module": "auth"
  }
}
```

## Mini example (step by step)

1. **User request:** "Run unit tests for auth module"
2. **Agent chooses tool:** Selects `run_tests` tool with `module = "auth"`
3. **Tool execution:** Agent calls `run_tests(module="auth")` and reads the output.
4. **Agent response:** Summarizes test results, highlights failures and suggests next steps.

## Key benefits

- Real data access (files, databases, APIs)
- Automation of repetitive tasks
- Repeatable and consistent actions
- Better and more accurate responses
- Extends LLM capabilities to real-world use cases

## Caution / safety

- Validate tool inputs to prevent unsafe commands.
- Restrict tool permissions (principle of least privilege).
- Confirm risky actions (e.g., delete, deploy, write).
- Use sandboxed environments for command execution.

---

[← Prev](07-planning-and-task-decomposition.md) | [Index](index.md) | [Next →](09-memory-in-ai-agents.md)
