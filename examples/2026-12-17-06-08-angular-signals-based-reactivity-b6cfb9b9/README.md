# Signals-based Reactivity Lesson

## Learning aim
Understand how a minimal **signal** system works: creating signals, derived/computed values, and effects that react to changes.

## Fundamentals
- **Signal**: a mutable container that holds a value and notifies dependents when it changes.
- **Computed**: a read‑only value derived from one or more signals. It re‑evaluates automatically when any of its dependencies change.
- **Effect**: a side‑effect function that runs whenever any signal it reads changes.

## How the code works
1. `Signal<T>` stores a value and a set of subscribers.
2. `computed<T>(fn)` creates a derived signal. While evaluating `fn`, a global `currentlyTracking` reference records which signals are accessed, establishing the dependency graph.
3. `effect(fn)` runs `fn` once and registers it as a subscriber to all signals read during that execution.
4. Updating a signal triggers all its subscribers, causing recomputation and effect re‑execution.

## Requirements
- Node.js (>=18)
- The project already includes `typescript`, `ts-node`, `jest`, and `ts-jest` via the provided `package.json`.

## Run the example
```bash
npm run start
```
You will see the console output from the demo `main()` function in `src/index.ts`.

## Run the tests
```bash
npm test
```
All tests are deterministic and validate the core behaviour of signals, computed values, and effects.

## Expected result
Running the example prints:
```
Initial count: 0
Double count: 0
Effect: count is 0, double is 0
--- Updating count to 1 ---
Effect: count is 1, double is 2
--- Updating count to 2 ---
Effect: count is 2, double is 4
```
The test suite passes with **0 failures**.

## Try changing it
- Add another computed value that depends on `doubleCount`.
- Create a second effect that only watches the new computed.
- Observe how updating the base signal propagates through the graph.
