# Step 12. Practical Dev Agent Workflow

- A developer agent can read a GitHub issue, inspect relevant files, suggest a patch, run tests and summarize the results.
- It uses LLM + tools to understand the codebase and perform real development tasks.
- Helps developers fix bugs faster and maintain code with less manual effort.

## Key point

Developer agents act like a pair programmer. They can read, understand, modify, test and explain code. Always keep human review before merging changes.

## End-to-end flow

```
GitHub Issue (Bug / Feature Request)
  → Planner (Understand & Plan)
  → File Reader / Search Tool (Read relevant files)
  → Code Generator (Suggest Patch)
  → Test Runner (Run Tests)
  → Reviewer (Validate Changes)
  → Final Summary (Results + Explanation)
```

## Step-by-step workflow

1. **Read issue** — Understand the problem from GitHub issue (description, logs, repro steps).
2. **Inspect code** — Search and read relevant files using tools (file search, code navigation).
3. **Create plan** — Decide what needs to be changed and which files to modify.
4. **Edit code** — Generate and apply patch to fix the issue.
5. **Run tests** — Execute relevant tests to verify the fix works.
6. **Return explanation** — Summarize changes, test results and reasoning.

## Sample code (concept)

```python
# Bug Fix Agent - Example

issue = "Login fails for empty password"
files = read_repo("auth/")           # read relevant files
patch = agent.fix(issue, files)      # generate patch
result = run_tests("auth")           # run tests

print("Patch Suggestion:")
print(patch)                         # diff / modified files
print("Test Status:", result.status) # pass / fail
print("Summary:", result.explanation) # reasoning
```

## Expected output

- Patch suggestion (diff / code changes)
- List of changed files
- Test status (pass / fail)
- Reasoning summary (what was fixed and why)

## Real use cases

- Bug fixing (e.g., fix login, handle edge cases)
- Code review (find issues and suggest improvements)
- Refactoring (improve code quality, remove duplication)
- PR description generation (summarize changes automatically)

## Tip

Always keep human review before merging agent-generated changes into production.

---

[← Prev](11-multi-agent-systems.md) | [Index](index.md) | [Next →](13-structured-outputs-for-agents.md)
