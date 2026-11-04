# Step 17. Debugging and PR Review Agents

- Debugging agents analyze logs, stack traces, tests and code diffs to find the root cause of an issue.
- PR review agents check code quality, security risks and potential issues in pull requests.
- They help developers fix bugs faster and maintain high quality code.

## Key point

Debugging and PR review agents act as an AI pair programmer to find issues early, suggest fixes and improve code quality.

## Debugging flow (how it works)

```
Bug Report / Logs (Error, Issue, Stacktrace)
  → Debugging Agent
  → Search Code, Read Logs, Run Tests
  → Root Cause (Find Issue)
  → Suggested Fix (Code Change / Patch)
```

## PR review flow (how it works)

```
Pull Request (Code Diff)
  → PR Review Agent
  → Check Code Style, Check Security Risks, Run / Review Tests, Find Risky Changes
  → Review Summary (Comments, Suggestions, Risks)
  → Improved Pull Request (Ready to Merge)
```

## What the agent should check?

- Failing tests and test coverage
- Null pointer / runtime errors
- API contract changes (breaking changes)
- Security issues (auth, injection, secrets)
- Performance regressions (slow queries, high CPU)
- Missing documentation or unclear logic

## Common signals and possible issues

| Signal | Possible issue |
| :--- | :--- |
| 500 errors in logs | Backend bug / unhandled exception |
| NullPointerException | Null value not handled |
| Failing auth test | Token / configuration issue |
| Slow database query | DB performance issue |
| Large code diff | High risk change |
| Secrets in diff | Security risk (e.g. API key) |

## Example — simple debug / review agent

```python
# Read logs and code diff, analyze and return summary
logs = read_logs()
diff = git_diff()
issues = analyze(logs, diff)
return review_summary(issues)
```

## Note

Always keep human review before merging important fixes. Agents help find issues and suggest changes, but final decision should be made by a developer.

---

[← Prev](16-building-a-coding-agent.md) | [Index](index.md) | [Next →](18-evaluation-observability-and-production-checklist.md)
