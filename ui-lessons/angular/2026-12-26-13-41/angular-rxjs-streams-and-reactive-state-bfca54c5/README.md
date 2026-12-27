# RxJS Streams and Reactive State

## Problem to solve
UI developers often struggle with keeping component state in sync while avoiding memory leaks from forgotten subscriptions. Manual subscription management leads to duplicated logic and bugs when components mount/unmount.

## Learning aim
Learn how to model component state as immutable streams, derive new values, and automatically clean up subscriptions using RxJS and a tiny helper class.

## Fundamentals
- **Observable** – a lazy data source that pushes values over time.
- **Subject** – an Observable that you can also emit values into.
- **BehaviorSubject** – a Subject that holds the latest value and emits it to new subscribers.
- **Subscription** – represents the execution of an Observable; calling `unsubscribe()` releases resources.
- **Derived stream** – an Observable created from other streams with operators like `map`.

## Mental model
```
input (actions) -> concept (state streams) -> result (derived values, UI)
```

## How the code works
1. `StateStore` holds a private `BehaviorSubject` representing the whole state.
2. Public `state$` exposes the state as a read‑only Observable.
3. `setState` merges a partial update and emits the new state.
4. `select` creates a derived stream for a slice of state using `map` and `distinctUntilChanged`.
5. The demo creates a store, updates counters, and logs derived values. Subscriptions are automatically disposed by calling `store.destroy()`.

## Code map
- Source: src/index.ts
- Tests: tests/index.test.ts

## Evidence and sources
- The RxJS overview (<https://rxjs.dev/guide/overview>) explains observable fundamentals used in the solution.
- The problem statement about leaking subscriptions is a common pain point documented in many Angular tutorials and matches the syllabus outcome of composing observable state with explicit lifetimes.

## Video storyboard
### Scene 1
**Narration**: "When a component mounts we need a clean way to hold its state."
**Visual**: Sketch of a component box with a small “state store” icon inside.
**Code moment**: Show `new StateStore({ count: 0 })`.

### Scene 2
**Narration**: "We update the store and automatically get a derived stream for the count value."
**Visual**: Arrow from store to a “count$” stream label.
**Code moment**: Show `store.select('count').subscribe(...)` and `store.setState({ count: 1 })`.

### Scene 3
**Narration**: "When the component is destroyed we call destroy, which unsubscribes all internal listeners."
**Visual**: Trash‑can icon over the subscription line.
**Code moment**: Show `store.destroy();` and comment that no further logs appear.

## Requirements
- Node.js 18+
- Dependencies listed in the contract (rxjs, jest, ts-jest, etc.)

## Run the example
```bash
npm run start
```
It will execute `src/index.ts` and log state changes to the console.

## Run the tests
```bash
npm test
```

## Expected result
The console output shows the initial count (0), then 1, then 2, and stops after `destroy()` is called. All Jest tests pass.

## Try changing it
- Add a new property `message` to the state and create a derived stream for it.
- Replace `BehaviorSubject` with a plain `Subject` and observe the difference in initial emission.
