# Step 16. Building a Coding Agent

- A coding agent can read repository files, search code, suggest edits, run tests, and summarize changes.
- It uses tools to interact with your codebase safely.
- Helps automate repetitive development tasks and speeds up the development process.

## Key point

A coding agent understands your task, uses tools to work with the codebase, and gives a clear summary of changes.

## Coding agent architecture (high level)

```
Developer Prompt (Natural Language)
  → Coding Agent (LLM + Tools)
      Tools: search_code, read_file, edit_file, run_tests, git_diff
  → Codebase (Your Repo)
  → Result Summary (Changes + Tests)
```

## Typical workflow

1. **Understand the task:** Read the developer prompt and identify what needs to be changed.
2. **Inspect the repository:** Search and read relevant files to understand the current code.
3. **Propose the change:** Plan the edits and show what will be modified.
4. **Apply the patch:** Modify the files using tools (e.g., `edit_file`).
5. **Run tests and explain:** Run tests to verify the change and summarize the results.

## Sample agent loop (pseudocode)

```python
# task: natural language request
task = "Add validation to signup API"

# plan the steps
plan = agent.plan(task)

# find relevant files
files = search_code(plan)

# apply changes
patch = edit_file(files)

# run tests to verify
result = run_tests()

# return final summary
return summarize(patch, result)
```

## Tools used by coding agent

| Tool | Why used |
| :--- | :--- |
| `search_code` | Find relevant files, functions or classes. |
| `read_file` | Read file contents to understand existing code. |
| `edit_file` | Apply code changes or create new files. |
| `run_tests` | Run unit/integration tests to verify the changes. |
| `git_diff` | Show the changes made in a readable diff format. |

## Tip

Best for bug fixes, refactors, tests, and documentation updates.

## Example use case — Add validation to signup API

1. **Developer prompt:** "Add email and password validation to the signup API and include tests."
2. **Agent actions:** Search for signup endpoint files; read existing validation logic; add input validation; run tests; show git diff and summary.
3. **Result:** Updated signup API with validation; added/updated test cases; all tests passing; summary of changes (files modified, what was added and why).

---

[← Prev](15-human-in-the-loop.md) | [Index](index.md) | [Next →](17-debugging-and-pr-review-agents.md)
