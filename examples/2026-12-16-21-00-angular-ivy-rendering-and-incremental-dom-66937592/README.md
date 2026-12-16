# Ivy‑style Rendering Demo

## Learning aim
Understand how a component can be described by a lightweight **render instruction set** similar to Angular Ivy’s instruction model, and how a simple renderer can turn those instructions into a virtual DOM tree.

## Fundamentals
* **Component definition** – an object with a template function that emits render instructions.
* **Render instructions** – tiny primitives (`text`, `elementStart`, `elementEnd`) that describe how to build a tree.
* **Renderer** – a pure TypeScript class that consumes instructions and produces a nested JSON representation of the UI.
* No Angular or React runtime is used; everything is in‑memory.

## How the code works
1. `Component` interface declares a `render` method that receives a `Renderer`.
2. `IvyRenderer` implements the instruction API (`elementStart`, `elementEnd`, `text`). It maintains an internal stack to build a tree of `Node` objects.
3. `AppComponent` uses the renderer to emit a small UI: a `<div>` containing a greeting and a nested `<span>`.
4. `main()` creates the renderer, runs `AppComponent.render`, and prints the resulting virtual tree.

## Requirements
* Node ≥ 18
* `tsx`, `typescript`, `jest`, `ts-jest` (provided by the surrounding syllabus infrastructure)

## Run the example
```bash
npm run start
```
The program prints a JSON representation of the UI tree to the console.

## Run the tests
```bash
npm test
```
The Jest suite validates that the renderer produces the expected tree.

## Expected result
Running `npm run start` prints something similar to:
```json
{"type":"div","children":[{"type":"#text","value":"Hello"},{"type":"span","children":[{"type":"#text","value":"World"}]}]}
```
The test suite checks for the exact same structure.

## Try changing it
* Add another element or attribute in `AppComponent.render`.
* Extend `IvyRenderer` with a `property` instruction and see how the tree changes.
* Replace the `console.log` with a function that serialises the tree differently.
