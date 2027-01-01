# React SSR and SSG Rendering Boundaries

## Problem to solve
UI developers frequently encounter mismatched markup when the same component renders differently on the server, at build time, or only in the browser. This leads to hydration errors, SEO gaps, and extra debugging time.

## Learning aim
Learn, using only TypeScript, how rendering strategy (SSR, SSG, client‑only) influences when data is fetched and what HTML string is produced.

## Fundamentals
- **SSR** – render on each request, data must be synchronously available.
- **SSG** – render once during build, data is static.
- **Client‑only** – render placeholder first, fetch data asynchronously after page load.

## Mental model
```
input (component + props) -> concept (render strategy) -> result (HTML string)
```

## How the code works
We model a tiny component that returns a string fragment. `Renderer` receives a strategy and a fetch function. Its `render` method:
1. For SSR/SSG calls the fetch function synchronously (or awaits if it returns a promise).
2. For client‑only uses a placeholder.
3. Calls the component with the data and wraps the result in a minimal HTML document.
All code is pure TypeScript – no React runtime, JSX, or DOM.

## Code map
- [src/index.ts](src/index.ts)
- [tests/index.test.ts](tests/index.test.ts)

## Evidence and sources
- React server‑side rendering docs (https://react.dev/reference/react-dom/server) describe `renderToString` requiring all data ready before rendering – supports our SSR branch.
- The same docs explain static generation as a one‑time `renderToString` call during build – matches our SSG implementation.
- Client‑side hydration examples show data fetched after load, which we simulate with an async placeholder path.

## Video storyboard
### Scene 1
**Narration:** "A component’s rendering strategy decides *when* its data is fetched."
**Visual:** Diagram with three arrows from *Component* to boxes labeled *SSR*, *SSG*, *Client*.
**Code moment:** Show the `Renderer.render` switch that selects the strategy.

### Scene 2
**Narration:** "SSR fetches data synchronously, so the server returns a complete HTML string."
**Visual:** Animation of a server sending full HTML to a browser.
**Code moment:** Highlight the `if (this.strategy !== 'client')` block that awaits the fetch result.

### Scene 3
**Narration:** "Client‑only rendering first returns a placeholder, then fills data later – a common source of mismatches."
**Visual:** Browser receives a skeleton page, then updates a paragraph.
**Code moment:** Show the async `await this.fetchData()` path and placeholder assignment.

## Requirements
- Node ≥ 18
- The provided `package.json` (scripts and allowed dependencies are already defined).

## Run the example
```bash
npm run start
```
The script logs three rendered HTML strings for SSR, SSG, and client‑only.

## Run the tests
```bash
npm test
```

## Expected result
The console output shows three distinct HTML documents:
1. **SSR** – contains the fetched message inline.
2. **SSG** – identical to SSR because data is static at build time.
3. **Client** – contains the placeholder `Loading…`.
The Jest suite asserts exactly these strings.

## Try changing it
- Change the `fetchData` implementation to return different values per call and observe that only SSR/SSG reflect the new value immediately.
- Switch the strategy to `'client'` and add a delay inside `fetchData` to see the placeholder effect in the rendered output.
