# Step 4. Questions 16–20: Patterns & reconciliation

### Question 16. What is a custom Hook, and how do you decide when to create one?

**Example**

```javascript
function useWindowSize() {
  const [size, setSize] = useState({
    width: window.innerWidth,
    height: window.innerHeight,
  });
  // logic ...
  return size;
}
```

**Key points**

- A custom Hook is a JavaScript function whose name starts with **`use`** and can call other Hooks.
- It lets you extract and reuse stateful logic across components.
- Create a custom Hook when you see repeated logic that uses state, effects, or other Hooks.
- Helps in code reuse, separation of concerns, and easier testing.
- Keep Hooks small, focused, and composable.

---

### Question 17. How does `useContext` work, and what performance problem can it cause?

**Example**

```javascript
const ThemeContext = createContext();

// Provider
<ThemeContext.Provider value={theme}>
  {children}
</ThemeContext.Provider>

// Consumer
const theme = useContext(ThemeContext);
```

**Key points**

- `useContext` lets components read values from a Context without prop drilling.
- When the context value changes, **all consuming components re-render**.
- **Performance problem:** Even components that don't use the changed part will re-render.
- **Fixes:** Split context, memoize value, `useContextSelector` (or libraries like Zustand, Redux).

---

### Question 18. How would you share state between sibling components without prop drilling?

**Approaches**

1. Lift state up to the nearest common parent.
2. Use Context API.
3. Use a global state manager (Redux, Zustand, Recoil, Jotai, etc.).
4. Use an event bus / pub-sub pattern.

**Key points**

- Prop drilling can make code hard to maintain.
- Context is good for medium-level sharing.
- For complex or large-scale apps, prefer a global state solution like Redux or Zustand.
- Choose based on app size, update frequency, and team preference.

---

### Question 19. What is reconciliation in React, and how does React decide what needs to change in the DOM?

**Key points**

- Reconciliation is the process React uses to update the DOM efficiently.
- React compares the previous and next UI (Virtual DOM).
- Uses a diffing algorithm with these heuristics:
  - Elements of different types produce different trees.
  - Keys help identify stable elements in lists.
- React builds a new Virtual DOM on every render.
- It compares the new tree with the previous one.
- Only the **minimal set of changes** are applied to the real DOM.
- **Keys** help React match items between renders for **better performance** and correct state preservation.

---

### Question 20. What is the Virtual DOM, and why doesn't "Virtual DOM = faster" tell the whole story?

**Key points**

- Virtual DOM is a lightweight JS representation of the real DOM.
- It allows React to batch updates and minimize direct DOM manipulations.
- But "Virtual DOM = faster" is an oversimplification.
- Performance depends on **many factors**: unnecessary re-renders, heavy computations, large components, poor state management, etc.
- If you re-render too often or create new objects/functions every render, it will still be slow.
- Write **efficient components**, use memoization, and profile your app.

## Takeaway

Custom Hooks and Context solve sharing and reuse, but reconciliation and the Virtual DOM only stay fast when you limit wasted renders and expensive work per render.

---

[Index](index.md) | [← Prev](03-questions-11-15-hooks-rules-and-refs.md) | [Next →](05-questions-21-25-lifecycle-and-forms.md)
