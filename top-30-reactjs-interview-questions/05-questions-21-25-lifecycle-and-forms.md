# Step 5. Questions 21–25: Lifecycle & forms

### Question 21. What happens when a parent component re-renders? Do all of its children re-render?

**Answer**

- By default, all child components re-render when their parent re-renders.
- React uses reconciliation to decide whether a child actually needs to update in the DOM.
- You can prevent unnecessary child re-renders using `React.memo()`, `useMemo`, or `useCallback`.
- So, parent re-render doesn't automatically mean all children will re-render.

**Example (when children update)**

- A parent re-render **does not force** all children to re-render in every case—memoized children can skip work.
- Children re-render when:
  - Their props change.
  - They use state or context that changed.

---

### Question 22. How does React preserve state between renders, and when does React reset a component's state?

**Answer**

- React keeps the state of a component between renders by matching the component's type and position in the tree.
- If a component is removed from the tree (unmount), its state is lost.
- Changing the component's **key** also makes React treat it as a new component, so the state is reset.

**Example**

- State is preserved between renders as long as the component keeps the **same position** in the UI tree and the **same key**.
- React resets a component's state when:
  - The component unmounts.
  - The component's **key changes**.

---

### Question 23. What is the difference between rendering and committing in React?

**Answer**

- **Rendering** is a “pure” phase—it calculates what the UI should look like.
- **Committing** is the phase where React applies those changes to the DOM and runs side effects.
- Rendering can happen **multiple times**, but committing happens only once per update.

**Example**

- **Rendering:** React is preparing the UI (creating the virtual DOM).
- **Committing:** React is applying the changes to the real DOM.

---

### Question 24. Why can changing a component's key cause its state to reset?

**Answer**

- React uses the key to keep track of components between renders.
- Changing the key tells React: “This is a different component now.”
- Therefore, React **unmounts** the old component and mounts a **new one**, resetting its state.

**Example**

- The **key** prop helps React identify a component's identity.
- When the key changes, React treats it as a **new component**.
- As a result, the previous state is discarded and the component is re-created with **fresh state**.

---

### Question 25. What is the difference between controlled and uncontrolled components?

**Answer**

- **Controlled components:** React controls the value through state and `onChange` handlers.
- **Uncontrolled components:** maintain their own internal state and don't rely on React state.
- Controlled components give you more control; uncontrolled components are simpler.

**Example**

- **Controlled component:** its value is controlled by React state (through props).
- **Uncontrolled component:** manages its own state internally (using refs).

## Takeaway

Identity in the tree (position and **key**) drives state lifetime; rendering plans updates and committing applies them; forms are either React-driven (controlled) or DOM-driven (uncontrolled).

---

[Index](index.md) | [← Prev](04-questions-16-20-patterns-and-reconciliation.md) | [Next →](06-questions-26-30-performance-and-modern-react.md)
