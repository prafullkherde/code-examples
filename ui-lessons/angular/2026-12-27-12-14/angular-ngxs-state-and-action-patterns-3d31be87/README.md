# NGXS‑style State Management Lesson

## Problem to solve
UI developers often struggle with boilerplate when updating multiple related pieces of UI state. With plain services each component must subscribe to many observables, and manual mutation can lead to inconsistent UI.

## Learning aim
Learn how a minimal, framework‑agnostic NGXS‑style store can centralise state, expose immutable snapshots, and handle actions declaratively.

## Fundamentals
- **State** – a plain object describing UI data.
- **Action** – a typed command that describes *what* should happen.
- **Store** – holds the current state, applies actions via reducers, and notifies subscribers.

## Mental model
```
User interaction -> dispatch Action -> Store updates State -> UI reads new State
```

## How the code works
The example defines a `CounterState` interface and two actions: `Increment` and `Reset`. `SimpleStore<T>` keeps the state in a private field, exposes a `select` getter for reading, and a `dispatch` method that runs a reducer function matching the action type. The reducer is a pure function returning the next state. Tests verify that dispatching actions produces the expected state.

## Code map
- Source: src/index.ts
- Tests: tests/index.test.ts

## Evidence and sources
- NGXS documentation (https://www.ngxs.io/) explains the concepts of state, actions and store, supporting the problem description about boilerplate and the solution of a centralised store.
- The syllabus outcome "Compare NGXS state transitions with RxJS and Component Store ownership boundaries" justifies the learning aim.

## Video storyboard
### Scene 1
**Narration**: "When a button is clicked, the UI needs to tell the app what to do."
**Visual**: Sketch of a button with a click arrow pointing to the word `Action`.
**Code moment**: Show the `Increment` class definition.

### Scene 2
**Narration**: "The store receives the action and runs a reducer to produce a new state."
**Visual**: Diagram of `Store` box receiving `Action` and outputting `State`.
**Code moment**: Show the `SimpleStore.dispatch` implementation.

### Scene 3
**Narration**: "Components read the latest state snapshot and render the UI."
**Visual**: UI component displaying the counter value.
**Code moment**: Show the test that checks `store.select.count` after dispatching.

## Requirements
- Node.js 18+
- The provided `package.json` already lists allowed dependencies.

## Run the example
```bash
npm run start
```
The script prints the initial count, increments it twice, resets, and logs each step.

## Run the tests
```bash
npm test
```
All Jest tests should pass.

## Expected result
Console output:
```
Initial: 0
After increment: 1
After increment: 2
After reset: 0
```
Tests confirm the same state transitions.

## Try changing it
Add a new `Decrement` action and update the reducer to handle it. Observe the updated test expectations.
