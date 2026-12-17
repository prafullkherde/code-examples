# ES6 & TypeScript Type‑Safe UI Contracts

## Learning aim
Understand how to model a UI component’s public contract with **generics**, **utility types**, and **decorators** so that the component can be used safely from any framework (Angular, React, etc.) without runtime errors.

## Fundamentals
* **Generics** – let a component work with any data shape while preserving type information.
* **Utility Types** – `Partial`, `Pick`, `Omit` help describe optional or narrowed props.
* **Class decorators** – attach metadata (e.g., a component name) without altering runtime behaviour, mimicking a framework‑agnostic registration.
* **Pure TypeScript model** – no real Angular/React imports; the example is an in‑memory representation of a UI contract.

## How the code works
1. `Component` is a generic class that receives a **Props** type.
2. The `@ComponentName` decorator stores the component’s logical name on the class constructor.
3. `render` returns a plain object that represents what would be rendered in a real UI library.
4. A helper type `ComponentProps<C>` extracts the **Props** type from any component subclass.
5. The test creates a concrete `UserCard` component, supplies partial props using `Partial`, and verifies the rendered output matches the expected shape.

## Requirements
* Node ≥ 18
* `tsx` for running the example (already in the provided `package.json` scripts)
* `jest` with `ts-jest` (also pre‑configured)

## Run the example
```bash
npm run start
```
You should see a JSON representation of the rendered component printed to the console.

## Run the tests
```bash
npm test
```
All tests must pass.

## Expected result
Running the script prints:
```json
{ "type": "UserCard", "props": { "name": "Alice", "age": 30 } }
```
The Jest test asserts the same structure.

## Try changing it
* Add a new optional prop (`email?: string`).
* Update the `UserCard` to render the email when provided.
* Adjust the test to cover the new case and watch the type system guide you.
