# Browser Platform Boundary Lesson

## Problem to solve
UI developers often mix direct browser APIs (like `localStorage` or event listeners) with framework code, making unit testing hard and leaking platform details into components. This leads to flaky tests and hard‑to‑mock code.

## Learning aim
Show how to isolate browser‑provided capabilities behind small, pure‑TypeScript abstractions so that UI logic can be tested without a real browser.

## Fundamentals
* **EventTarget** – the DOM contract for adding/removing listeners and dispatching events.
* **Storage** – `localStorage` offers a simple key/value string store.
* **Renderer** – a pure function that turns a data model into a string representation (simulating SSR/SSR‑friendly output).
* **Dependency inversion** – UI code depends on interfaces, not concrete browser globals.

## Mental model
```
User action -> EventDispatcher (abstraction) -> UI logic -> Renderer -> string result
```

## How the code works
1. `IBrowser` defines the minimal contract we need: `on`, `off`, `emit`, `getItem`, `setItem`.
2. `InMemoryBrowser` implements that contract using plain objects; it mimics the browser but works in any JS environment.
3. `createCounterComponent` receives an `IBrowser` and returns a function `render()` that reads a counter value from storage and subscribes to a `increment` event.
4. When the `increment` event is emitted, the component updates storage and the next call to `render()` reflects the new value.
5. All pieces are pure TypeScript – no real DOM, no `fetch`, no Angular/React runtime.

## Code map
* [src/index.ts](src/index.ts) – implementation of the abstraction and the sample component.
* [tests/index.test.ts](tests/index.test.ts) – deterministic Jest tests exercising the component via the in‑memory browser.

## Evidence and sources
* MDN EventTarget docs – show the standard event API we are mirroring. (supports the claim that UI code can rely on a minimal `on/off/emit` contract.)
* MDN localStorage docs – provide the real‑world storage API we abstract. (supports the need to separate storage access.)
* Syllabus outcome *"Separate browser‑provided capabilities from framework code and define safe, testable platform boundaries."* – this lesson directly implements that outcome.

## Video storyboard
### Scene 1
**Narration**: "When building UI components we often reach directly for `localStorage` or `addEventListener`, which ties our code to the browser."
**Visual**: Sketch of a component calling `window.addEventListener` and `localStorage.setItem`.
**Code moment**: Show the raw, un‑abstracted snippet (omitted in the lesson).

### Scene 2
**Narration**: "We create a tiny interface that captures just the bits we need, and provide an in‑memory implementation for tests."
**Visual**: Diagram of `IBrowser` → `InMemoryBrowser` and arrows pointing to component.
**Code moment**: Highlight the `IBrowser` definition and `InMemoryBrowser` class.

### Scene 3
**Narration**: "Now the component can be exercised in a deterministic test, and the same code works in the real browser by swapping the implementation."
**Visual**: Test runner passing, then a browser console log showing the rendered string.
**Code moment**: Show the Jest test calling `browser.emit('increment')` and asserting the rendered output.

## Requirements
* Node.js 18+ with the provided `package.json`.
* No additional runtime dependencies; everything runs in pure TypeScript.

## Run the example
```bash
npm run start
```
This executes `src/index.ts` which logs the initial render, emits an `increment` event, and logs the updated render.

## Run the tests
```bash
npm test
```
The Jest suite validates the component behavior using the in‑memory browser.

## Expected result
* Console output shows `Counter: 0` then `Counter: 1`.
* All Jest tests pass.

## Try changing it
* Replace `InMemoryBrowser` with a wrapper around the real `window` object and run the example in a browser.
* Add a new event `reset` and update the component to handle it.
