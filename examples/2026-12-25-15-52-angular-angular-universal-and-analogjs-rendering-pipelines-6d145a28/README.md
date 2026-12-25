# Angular‑Universal‑Analog: Simulating Server‑Side Rendering in Pure TypeScript

## Problem to solve
UI developers often need to render a component both on the server (for SEO and first‑paint speed) and on the client (for interactivity). In real Angular projects this involves `@angular/platform-server`, `renderModule`, and hydration logic, which is heavyweight for a learning exercise. The pain point is understanding the data flow and lifecycle without setting up a full build pipeline.

## Learning aim
Learn how server‑side rendering (SSR), client‑side hydration, and static‑site generation (SSG) can be modelled with plain TypeScript. You will see how a component’s **render** function is executed twice – once with mock server data and once in the browser – and how the result is reconciled.

## Fundamentals
* **Component** – a class with an `input` property and a `render()` method that returns a string.
* **Renderer** – a function that calls `component.render()` with a data source.
* **SSR** – runs the renderer on the server, producing HTML.
* **Hydration** – runs the same renderer on the client, compares the markup, and attaches behaviour.
* **SSG** – runs SSR at build time and writes the markup to a static file (simulated in‑memory).

## Mental model
```
input (props) -> Component.render() -> HTML string
```
The same input travels through two environments (server, client) and yields the same result when the component is pure.

## How the code works
* `Component` is a generic class that stores `props` and defines `render()`.
* `MockServer` provides data (`title`) that would normally come from an HTTP request.
* `renderOnServer(component)` calls `component.render()` with server data and records the markup.
* `renderOnClient(component, previousMarkup)` calls `render()` again with the same data, compares the new markup with `previousMarkup` and logs whether hydration succeeded.
* `simulateBuild()` runs SSR once and stores the markup in an in‑memory “static files” map, representing SSG.
* The test suite verifies that server, client, and SSG outputs are identical.

## Code map
* [src/index.ts](src/index.ts) – implementation of the component model and the three rendering pipelines.
* [tests/index.test.ts](tests/index.test.ts) – Jest tests that assert deterministic behaviour.

## Evidence and sources
* Angular Universal guide – explains the need for SSR and hydration: <https://angular.dev/guide/ssr> (supports the problem statement).
* The same guide describes how a server module renders a component to a string, which our `renderOnServer` mirrors (supports the solution description).

## Video storyboard
### Scene 1
**Narration**: "When a page loads, the server can pre‑render HTML so search engines see content immediately."
**Visual**: Sketch of a server box sending an HTML string to a browser.
**Code moment**: Highlight `renderOnServer` call in `src/index.ts`.

### Scene 2
**Narration**: "After the HTML arrives, the client runs the same component code to attach interactivity – this is hydration."
**Visual**: Browser window with a check‑mark indicating "hydrated".
**Code moment**: Highlight `renderOnClient` comparison logic.

### Scene 3
**Narration**: "For static sites we can run the server renderer once at build time and store the result as a file."
**Visual**: Build pipeline diagram ending in a static HTML file.
**Code moment**: Highlight `simulateBuild` and the in‑memory `staticFiles` map.

## Requirements
* Node ≥ 18
* `tsx`, `jest`, `ts-jest` (provided by the syllabus package config)

## Run the example
```bash
npm run start
```
The script prints server markup, client hydration status, and the simulated static file content.

## Run the tests
```bash
npm test
```
All tests should pass.

## Expected result
* Server markup: `<h1>Hello, Angular‑Universal‑Analog!</h1>`
* Client hydration: "Hydration successful – markup matches".
* Static file map contains the same markup under the key `"/index.html"`.

## Try changing it
* Modify `MockServer.title` to a different string and observe that both server and client outputs change identically.
* Introduce a deliberate mismatch in `renderOnClient` (e.g., change the component’s template) and watch the hydration check fail.
