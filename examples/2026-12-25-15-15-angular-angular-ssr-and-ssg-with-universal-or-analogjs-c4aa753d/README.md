# Angular SSR & SSG Conceptual Lesson

## Problem to solve
UI developers often write components that work in the browser but struggle to reuse the same markup on the server for SEO and initial‑page‑load performance. Without a clear separation they end up duplicating templates or using fragile string concatenation.

## Learning aim
Show how a pure TypeScript model can represent a component tree, render it to an HTML string (SSR) and later reuse the same tree on the client (hydration) without any Angular runtime.

## Fundamentals
* **VNode** – a lightweight virtual node describing a tag, optional props and children.
* **render** – a pure function that walks a VNode tree and returns an HTML string.
* **SSR** – calling `render` on the server to produce markup.
* **Hydration hint** – the same VNode shape can be sent to the client for later diffing.

## Mental model
```
input   ->  VNode tree  ->  result (HTML string)
```

## How the code works
1. `VNode` interface defines the shape of a virtual node.
2. `createElement` is a helper that builds a VNode.
3. `render` recursively converts a VNode (or plain string) into markup.
4. `renderPage` builds a small page tree representing an Angular route and returns the rendered HTML.
5. Tests import `renderPage` and assert the exact HTML output.

## Code map
- src/index.ts – implementation of VNode, helpers and `renderPage`
- tests/index.test.ts – Jest test that validates the rendered string

## Evidence and sources
* https://angular.dev/guide/ssr – explains why SSR is needed for Angular routes (supports the problem statement).
* The same guide describes the concept of a server‑side “rendered string” that can be sent to the client (supports the solution claim).

## Video storyboard
### Scene 1
**Narration**: "When a page loads, the browser first needs HTML. Angular developers usually wait for the client to bootstrap, hurting SEO."
**Visual**: Sketch of a blank browser window with a loading spinner.
**Code moment**: Show the `renderPage` function signature.

### Scene 2
**Narration**: "We can describe the UI as a tree of virtual nodes – a simple data structure that works on any platform."
**Visual**: Diagram of a VNode object with `type`, `props`, `children`.
**Code moment**: Highlight the `VNode` interface and `createElement` helper.

### Scene 3
**Narration**: "A pure `render` function walks the tree and returns an HTML string that can be sent from the server."
**Visual**: Animation of the tree being transformed into `<h1>` and `<p>` tags.
**Code moment**: Show the recursive `render` implementation and the expected test output.

## Requirements
* Node.js 18+
* The provided `package.json` with TypeScript, Jest and ts-node support.

## Run the example
```bash
npm run start
```
The command runs `tsx src/index.ts` and prints the rendered HTML to the console.

## Run the tests
```bash
npm test
```
Jest will execute the test suite and report success.

## Expected result
Running the script prints:
```
<h1>Welcome to SSR</h1><p>This page was rendered on the server.</p>
```
The test passes with the same string.

## Try changing it
* Add another child element (e.g., a list) in `renderPage` and update the expected string in the test.
* Modify `createElement` to accept a `props` object and render attributes.
