# Step 3. Questions 11–15: Hooks rules & refs

### Question 11. What are the Rules of Hooks, and why can't Hooks be called inside loops or conditions?

**Rules of Hooks**

1. Only call Hooks at the **top level**.
2. Only call Hooks from **React functions** (function components or custom Hooks).
3. Don't call Hooks inside **loops, conditions, or nested functions**.

**Key points**

- Hooks rely on call order to associate state with the correct component.
- If Hooks are called conditionally or inside loops, the order changes between renders.
- This breaks React's internal state mapping and leads to bugs.
- Always keep Hooks at the top level of your component or custom Hook.

---

### Question 12. What is the difference between `useState` and `useReducer`, and when would you choose `useReducer`?

| Feature | `useState` | `useReducer` |
| :--- | :--- | :--- |
| **Purpose** | Manage simple state | Manage complex state with multiple sub-values |
| **State update** | Direct value | Dispatch actions |
| **Logic location** | Scattered in component | Centralized in reducer function |
| **Best for** | Simple state | Complex state / many related updates |

**Key points**

- Use `useState` for simple state (string, number, boolean, object).
- Use `useReducer` when state logic is complex, involves multiple sub-values, or the next state depends on an action type.
- `useReducer` makes state transitions predictable and easier to test.

---

### Question 13. Why should you use a functional state update like `setCount(c => c + 1)`?

**Example**

- `setCount(c => c + 1);` — correct when the next value depends on the previous one
- `setCount(count + 1);` — may use a stale value if updates are batched or async

**Key points**

- Functional updates always use the **latest state value**.
- Avoids stale closure issues in async updates or effects.
- Important when multiple state updates are batched together.

---

### Question 14. What is `useRef`, and how is it different from `useState`?

| Feature | `useState` | `useRef` |
| :--- | :--- | :--- |
| **Stores** | State value | Mutable value (ref) |
| **Triggers re-render** | Yes | No |
| **Update method** | `setState()` | `ref.current = value` |
| **Use case** | UI/state changes | DOM access, timers, mutable values |

**Key points**

- `useRef` returns a mutable object with a `.current` property.
- You can change `.current` without causing a re-render.
- Commonly used for DOM references, timers, storing previous values, etc.

---

### Question 15. Why does updating a `useRef` value not cause a re-render?

**Example**

```javascript
const countRef = useRef(0);
countRef.current = countRef.current + 1; // no re-render
```

**Key points**

- React only re-renders when **state or props** change.
- `useRef` updates **do not trigger** a re-render.
- The value is stored outside of the rendering cycle.

## Takeaway

Hooks must run in a stable order; pick `useState` or `useReducer` by complexity, use functional updaters when the prior value matters, and use `useRef` for mutable data that should not drive UI updates.

---

[Index](index.md) | [← Prev](02-questions-6-10-rerenders-and-memoization.md) | [Next →](04-questions-16-20-patterns-and-reconciliation.md)
