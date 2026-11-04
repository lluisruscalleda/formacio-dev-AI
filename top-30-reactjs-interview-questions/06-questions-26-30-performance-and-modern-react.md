# Step 6. Questions 26–30: Performance & modern React

### Question 26. How would you optimize a React application that has unnecessary re-renders?

**Answer**

1. Use `React.memo()` for memoizing components.
2. Use `useMemo()` and `useCallback()` for expensive calculations and functions.
3. Avoid inline functions and objects in JSX.
4. Lift `state` up only when necessary.
5. Use `useRef()` for values that don't need to trigger re-render.
6. Split large components into smaller ones.
7. Use virtualization for long lists (e.g., `react-window`).

**Key points**

- Re-renders happen when `props`, `state`, or `context` change.
- The goal is to re-render only what actually needs to update.
- Profile your app using **React DevTools Profiler** to find bottlenecks.
- Optimize step by step—measure, optimize, then measure again.

---

### Question 27. What is code splitting in React, and how does `React.lazy()` work with `Suspense`?

**Answer**

- Code splitting is the technique of splitting your code into smaller chunks which are loaded on demand.
- `React.lazy()` lets you import a component lazily (asynchronously).
- `Suspense` is used to show a fallback UI while the lazy component is loading.

**Example**

```javascript
const MyComp = React.lazy(() => import("./MyComp"));

function App() {
  return (
    <Suspense fallback={<div>Loading...</div>}>
      <MyComp />
    </Suspense>
  );
}
```

**Key points**

- This reduces the initial bundle size.
- The component is loaded only when it's needed.
- Improves performance by reducing load time and memory usage.

---

### Question 28. What is the difference between Context API, Redux, and other external state-management solutions?

| Solution | When to use | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Context API** | Small to medium apps, simple state | Built-in, easy to use, no extra libs | Can cause re-renders, not great for large or complex state |
| **Redux (Toolkit)** | Large apps, complex state, many updates | Predictable, powerful devtools, middlewares | Boilerplate (less with RTK), learning curve |
| **Other (Zustand, Jotai, Recoil, etc.)** | Modern apps, fine-grained state, performance focus | Less boilerplate, better performance | Smaller ecosystem (than Redux) |

**Key points**

- Context is good for theme, user info, or infrequently changing data.
- Redux is ideal for complex, global state with many interactions.
- Other libraries focus on simplicity, minimal re-renders, and better performance.
- Choose based on app size, team familiarity, and requirements.

---

### Question 29. What are React Server Components, and how are Server Components different from Client Components?

**Key points**

- Server Components (RSC) run on the server, not in the browser.
- They can fetch data directly and don't send JS to the client.
- Client Components run in the browser and handle interactivity (`useState`, `useEffect`, etc.).
- RSCs reduce bundle size and improve performance.

| Feature | Server Components | Client Components |
| :--- | :--- | :--- |
| **Where they run** | On the server | In the browser |
| **Can use Hooks** | No (only async/await for data) | Yes (`useState`, `useEffect`, etc.) |
| **Access to data** | Directly on the server | Needs fetch / API call |
| **Bundle size** | Not sent to client | Sent to client |
| **Interactivity** | No interactivity | Fully interactive |

---

### Question 30. What is hydration, and what can cause a hydration mismatch in a React application?

**Answer**

- Hydration is the process where React attaches event listeners to the server-rendered HTML, making the page interactive.

**Common causes of hydration mismatch**

1. Using non-deterministic values like `Date.now()` or `Math.random()` during render.
2. Different data between server and client (e.g., user agent, `localStorage`, cookies).
3. Conditional rendering that depends on browser-only APIs like `window` or `document`.
4. Invalid HTML nesting (e.g., a `<p>` inside another `<p>`) that the browser corrects differently than React expects.
5. Extra whitespace or formatting differences between server HTML and client render.
6. Browser extensions that modify the DOM before React hydrates.

**Key points**

- Server and client must produce the same initial UI for hydration to succeed.
- Fix mismatches by rendering the same markup on server and client, deferring browser-only logic to `useEffect`, or using `suppressHydrationWarning` only where documented as safe.

## Takeaway

Measure before memoizing; split code for load time; pick Context, Redux, or lighter stores by scale; use RSC for server data and client components for interactivity; keep server and client markup aligned to avoid hydration errors.

---

[Index](index.md) | [← Prev](05-questions-21-25-lifecycle-and-forms.md)
