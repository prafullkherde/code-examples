# NgRx Component Store vs Global Store

## Problem to solve
UI developers often struggle to decide whether to keep state in a global NgRx Store, which can become noisy and cause unrelated components to re‑render, or to use a lightweight local Component Store for isolated UI logic. The pain points are boilerplate, over‑fetching, and difficulty reasoning about where a piece of state lives.

## Learning aim
Understand the trade‑offs between a global store and a focused Component Store by implementing a tiny in‑memory model of both patterns and seeing how they behave in the same scenario.

## Fundamentals
* **Global Store** – a single immutable state object with actions that any part of the app can dispatch.
* **Component Store** – a scoped store that owns a slice of state, exposing `setState` and selectors that only the owning component uses.
* **Pure TypeScript** – we model both stores with simple classes, no Angular runtime.

## Mental model
```
User clicks button -> GlobalStore or ComponentStore updates state -> UI reads derived value
```

## How the code works
* `GlobalStore` holds an `AppState` with a `counter` value. `dispatch` accepts an `Action` and produces a new state.
* `ComponentStore` is instantiated per component and holds its own `counter`. It offers `increment()` and a `selectCounter` getter.
* The `demo` function shows both stores reacting to the same logical event and returns the final counters.

## Code map
* Source: src/index.ts
* Tests: tests/index.test.ts

## Evidence and sources
* The official NgRx Component Store guide (https://ngrx.io/guide/component-store) explains the purpose of a focused store – supports the *solution claim* that a Component Store reduces unrelated updates.
* NgRx Store documentation (https://ngrx.io/guide/store) describes the global action‑reducer flow – supports the *problem claim* about global boilerplate.

## Video storyboard
### Scene 1
**Narration**: "When a button is clicked, many parts of a large app may listen to the same global action, causing unnecessary work."
**Visual**: Sketch of a giant store with many arrows pointing to unrelated components.
**Code moment**: Show `GlobalStore.dispatch({type:'INC'})` in `src/index.ts`.

### Scene 2
**Narration**: "A Component Store lives next to the component that needs the data, keeping the update surface tiny."
**Visual**: Small box labeled Component Store with a single arrow to its component.
**Code moment**: Show `componentStore.increment()` in `src/index.ts`.

### Scene 3
**Narration**: "Both approaches produce the same result, but the Component Store isolates side effects and improves testability."
**Visual**: Side‑by‑side comparison of final counter values.
**Code moment**: Show the `demo()` return value and the Jest assertion.

## Requirements
* Node 18+, TypeScript 5+, Jest (provided by the syllabus).

## Run the example
```bash
npm run start
```
This prints the counters returned by `demo()`.

## Run the tests
```bash
npm test
```

## Expected result
The console logs `Global counter: 1, Component counter: 1`. The test passes, confirming both stores incremented once.

## Try changing it
* Add another `increment()` call to the component store only – observe the differing results.
* Replace the action type with a decrement and update the reducer – see the counters go down.
