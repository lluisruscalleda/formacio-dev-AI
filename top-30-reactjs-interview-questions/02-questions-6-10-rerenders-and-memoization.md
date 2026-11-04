# Step 2. Questions 6–10: Re-renders & memoization

### Question 6. What causes a React component to re-render?

**Causes**

1. **State update** (`useState`, `useReducer`)
2. **Props change** from parent
3. **Context value change**
4. **Parent re-render** (even if props are same, unless memoized)
5. **`forceUpdate()`** (class components)

**Key points**

- When any of the above happens, React schedules a re-render for that component.
- If props/state/context values are shallowly different, React re-renders the component.
- React uses reconciliation to figure out what needs to be updated in the DOM.

---

### Question 7. Why can `useMemo` and `useCallback` actually make your application slower?

**Reasons**

- They add extra memory usage.
- They add comparison cost (deps check).
- Overusing them adds unnecessary complexity.
- Only useful when it actually prevents expensive re-computations or re-renders.

**Key points**

- If the computation is cheap, memoization overhead can be higher.
- If dependencies change frequently, memoization won't help.
- Premature optimization can make code harder to read and maintain.

---

### Question 8. What is the difference between `useMemo`, `useCallback`, and `React.memo()`?

| Hook / API | What it does | Returns | Use for |
| :--- | :--- | :--- | :--- |
| `useMemo` | Memoizes a computed value | Memoized value | Expensive calculations (values) |
| `useCallback` | Memoizes a function reference | Memoized function | Passing callbacks to child components |
| `React.memo()` | Memoizes a component | Memoized component | Prevent re-render of functional components |

**Key points**

- `useMemo` and `useCallback` are **Hooks** used inside components.
- `React.memo()` is a **HOC** (Higher Order Component).
- All help in performance optimization but are used in different scenarios.

---

### Question 9. Why are key props important in React lists, and why is using an array index as a key risky?

**Why key is important**

- Helps React identify which items changed, added, or removed.
- Improves performance.
- Maintains component state correctly.

**Why index as key is risky**

- If list order changes, state may get mixed up.
- Can cause unnecessary re-renders.
- Leads to bugs in dynamic lists (insert, delete, sort).

**Key points**

- Always use a **stable and unique id** as key whenever possible.
- Avoid using index unless the list is static (no reordering, no insertion/deletion).

---

### Question 10. What is the difference between `useEffect` and `useLayoutEffect`?

| Hook | When it runs | Use case | Does it block paint? |
| :--- | :--- | :--- | :--- |
| `useEffect` | After render and paint | Data fetching, subscriptions | No |
| `useLayoutEffect` | Synchronously after DOM mutations, before paint | Measuring layout, avoiding flicker | Yes |

**Key points**

- `useLayoutEffect` runs synchronously after DOM mutations but before the browser paints.
- Use `useLayoutEffect` only when you need to perform DOM measurements or prevent visual flickers.

## Takeaway

Re-renders have clear triggers; memoization helps only when the saved work outweighs its cost, and keys plus the right effect Hook keep lists and side effects correct.

---

[Index](index.md) | [← Prev](01-questions-1-5-effects-and-state.md) | [Next →](03-questions-11-15-hooks-rules-and-refs.md)
