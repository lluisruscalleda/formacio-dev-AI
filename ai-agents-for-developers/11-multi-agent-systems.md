# Step 11. Multi-Agent Systems

- Sometimes a single agent is not enough to handle complex tasks.
- Multiple specialized agents can collaborate, each handling a specific role.
- This approach helps in larger workflows like code changes, repository analysis, testing, and feature development.

## Key point

Multi-agent systems combine the strengths of multiple specialized agents to solve complex tasks more effectively.

## Example multi-agent flow

```
User Task (Feature Request / Bug Fix)
  → Planner Agent (breaks task into steps)
  → Coder Agent (writes / modifies code)
  → Reviewer Agent (checks code quality)
  → Tester Agent (runs tests)
  → Final Output (Merged Code + Summary)
```

## When to use?

- Large code changes with multiple files.
- Repository-wide analysis and refactoring.
- Test + review workflows.
- Research + implementation tasks (e.g., new feature development).

## Single agent vs multi-agent

| Aspect | Single agent | Multi-agent |
| :--- | :--- | :--- |
| **Simplicity** | Simple to set up and use. | More complex to set up. |
| **Specialization** | Handles all tasks generally. | Each agent has specific expertise. |
| **Coordination** | Easy (no coordination needed). | Harder (requires agent coordination). |
| **Use case** | Small and simple tasks. | Larger and complex workflows. |

## Role examples

| Agent | Role / description |
| :--- | :--- |
| **Planner agent** | Breaks down the user task into smaller steps and creates a plan. |
| **Coder agent** | Writes or modifies code based on the plan. |
| **Reviewer agent** | Reviews the code for correctness, logic, security, and best practices. |
| **Tester agent** | Runs tests (unit/integration) and validates that the changes work. |

## Sample workflow (pseudo code)

```python
# Multi-agent workflow
plan = planner_agent.create_plan(user_task)
code = coder_agent.implement(plan)
review = reviewer_agent.review(code)
test_result = tester_agent.run_tests(code)

if test_result.passed:
    merge_summary = generate_summary(code, review)
    print("✅ Code ready to merge!")
else:
    print("❌ Tests failed. Please check and fix.")
```

## Note

Having too many agents can increase latency and coordination overhead. It's important to design the right number of agents for your use case.

## Tip

Use multiple agents when the task is complex enough to need specialization.

---

[← Prev](10-rag-for-developer-agents.md) | [Index](index.md) | [Next →](12-practical-dev-agent-workflow.md)
