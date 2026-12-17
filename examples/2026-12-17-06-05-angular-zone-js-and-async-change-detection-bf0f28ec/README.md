# Zone‑less async rendering example

## Learning aim
Understand how an asynchronous task notification can trigger a re‑render in a UI framework and how a **zone‑less** approach changes the contract: the framework no longer relies on a global monkey‑patched async API, but instead requires explicit notification.

## Fundamentals
- **Zone.js (conceptual)**: patches `setTimeout`, `Promise`, DOM events etc. and notifies the framework when a macro‑task finishes.
- **Zone‑less model**: the framework does **not** patch globals. Instead, the developer calls a `notifyChange()` function after async work.
- We will model a tiny renderer that keeps a state object and a `render()` function that prints the state.
- The `AsyncTaskRunner` class simulates an async operation and, depending on the mode, either uses a simulated zone to auto‑notify or requires manual notification.

## How the code works
1. `Renderer` stores a simple `count` state and provides `increment()` to change it.
2. `Renderer.render()` returns a string representation of the current state.
3. `AsyncTaskRunner` receives a `Renderer` and a flag `useZone`. 
   - When `useZone` is `true`, the runner automatically calls `renderer.notifyChange()` after the async delay (simulating a zone). 
   - When `useZone` is `false`, the runner **does not** call the notification; the caller must invoke `renderer.notifyChange()` manually.
4. The test suite runs the runner in both modes and asserts that the rendered output matches expectations.

## Requirements
- Node 20+ (for native ESM support)
- `tsx` to execute TypeScript directly (already in the provided `package.json` scripts)
- `jest` with `ts-jest` for the tests (also pre‑configured)

## Run the example
```bash
npm run start   # executes src/index.ts
```
You will see two render outputs printed to the console – one for the zone‑based run and one for the zone‑less run.

## Run the tests
```bash
npm test
```
The test suite checks that the renderer produces the correct string after async work in both modes.

## Expected result
When you run the example you should see something like:
```
[zone] render: count = 1
[zone‑less] render: count = 1
```
The test output should end with `PASS` for all test cases.

## Try changing it
- Modify `Renderer` to hold additional fields and update `render()` accordingly.
- Change the async delay in `AsyncTaskRunner` to see the effect of longer tasks.
- Switch `useZone` to `false` and forget to call `notifyChange()` – notice that the rendered output stays stale, demonstrating why explicit notification is required in a zone‑less world.
