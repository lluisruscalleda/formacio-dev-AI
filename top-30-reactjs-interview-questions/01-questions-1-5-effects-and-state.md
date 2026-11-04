# Step 1. Questions 1–5: Effects & state

### Question 1. Why does `useEffect` sometimes run more than once, and how do you prevent unnecessary or infinite re-runs?

**Example**

```javascript
useEffect(() => {
  // side effect
  fetchData();
  return () => cancelRequest();
}, [userId]); // runs when userId changes
```

**Key points**

- In React 18 Strict Mode (development), `useEffect` runs twice on mount to help detect side-effect bugs.
- It also runs again whenever a value in the dependency array changes.
- To prevent unnecessary or infinite re-runs:
  - Provide the correct dependency array.
  - Memoize functions/values with `useCallback` / `useMemo`.
  - Avoid creating new objects/arrays in render.
  - Use empty array `[]` to run only once (on mount).

---

### Question 2. What happens if you forget a dependency in the `useEffect` dependency array?

**Key points**

- The effect will not run when that dependency changes.
- This can lead to **stale data**, **incorrect behavior**, or bugs that are hard to track.
- ESLint (`react-hooks/exhaustive-deps`) helps catch missing dependencies.

---

### Question 3. What is a stale closure in React, and how can it cause bugs?

**Example (stale closure)**

```javascript
useEffect(() => {
  const id = setInterval(() => {
    console.log(count); // may log old count
  }, 1000);
  return () => clearInterval(id);
}, []); // count is missing -> stale value
```

**Key points**

- A stale closure happens when a function “remembers” old values from when it was created.
- It can cause bugs because the function uses **outdated state** or **props**.
- Fix by adding dependencies, using functional updates, or `useRef` to hold latest values.

---

### Question 4. Why does React sometimes batch multiple state updates into a single re-render?

**Key points**

- Batching improves **performance** by reducing the number of re-renders.
- In React 18, automatic batching is enabled for updates inside events, promises, timeouts, and more.
- React waits until the end of the event loop, then updates the state once.

---

### Question 5. Why doesn't calling `setState` immediately update the state variable?

**Example**

```javascript
setCount(count + 1);
console.log(count); // still old value
```

**Key points**

- `setState` (or the updater from `useState`) is **asynchronous**.
- React schedules the update and may batch it with other updates.
- The state variable you read right after `setState` is still the old value.

## Takeaway

Effects and state updates are scheduled and batched—always think in terms of dependencies, closures, and the next render, not synchronous reads after `setState`.

---

[Index](index.md) | [Next →](02-questions-6-10-rerenders-and-memoization.md)
