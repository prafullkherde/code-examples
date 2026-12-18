# In‑memory JavaScript Runtime Model for UI Developers

## Problem to solve
UI developers often debug why a component re‑renders late or why a promise resolves after the view updates. The root cause is usually hidden in the JavaScript event loop, module loading, and async boundaries. Without a mental model they chase DOM symptoms instead of the underlying language primitives.

## Learning aim
Build a tiny, pure‑TypeScript model that represents values, functions, modules and the asynchronous event‑loop. Use it to simulate how a UI framework schedules work.

## Fundamentals
* **Value** – primitive data (`number`, `string`, `boolean`).
* **Function** – callable object that can capture a lexical environment.
* **Module** – a container that exports values/functions.
* **Task queue** – array of callbacks that run after the current call stack (micro‑tasks) or later (macrotasks).

## Mental model
```
input  ->  model (values, functions, task queue)  ->  result (ordered execution)
```

## How the code works
* `Value` and `Fn` classes wrap primitive values and callable logic.
* `Module` stores named exports and resolves them lazily.
* `Scheduler` mimics the JavaScript event loop: `queueMicrotask` runs before `setTimeout`.
* The `demo()` function creates two modules, schedules a micro‑task and a macro‑task, and returns the order of execution as a string array.

## Code map
* Source: [src/index.ts](src/index.ts)
* Tests: [tests/index.test.ts](tests/index.test.ts)

## Evidence and sources
* MDN *JavaScript Guide* explains values, functions and modules – supports the **Fundamentals** section.
* MDN *Asynchronous* article describes micro‑tasks vs macrotasks – supports the **Scheduler** implementation.

## Video storyboard
### Scene 1
**Narration**: "When a UI framework loads a module, it receives plain values and functions."
**Visual**: Sketch of a box labelled *Module* with arrows pointing to *Value* and *Fn* objects.
**Code moment**: `new Module({ count: new Value(0), inc: new Fn(() => ...) })`

### Scene 2
**Narration**: "Async code is queued – micro‑tasks first, then macrotasks."
**Visual**: Two queues side‑by‑side labelled *Micro‑task* and *Macro‑task*.
**Code moment**: `scheduler.queueMicrotask(()=>log.push('micro'))`

### Scene 3
**Narration**: "Running the demo shows the exact order the framework would execute callbacks."
**Visual**: Timeline with markers: `sync → micro → macro`.
**Code moment**: `expect(demo()).toEqual(['sync','micro','macro'])`

## Requirements
* Node 20+ with the provided `package.json`.
* Run `npm install` to install dev dependencies.

## Run the example
```bash
npm run start
```
The script prints the execution order to the console.

## Run the tests
```bash
npm test
```
All Jest tests must pass.

## Expected result
Running the demo logs:
```
[ 'sync', 'micro', 'macro' ]
```
The test suite asserts the same array.

## Try changing it
Add another `setTimeout` or `queueMicrotask` inside a module function and observe how the order changes. This mirrors adding more async effects in a real UI component.
