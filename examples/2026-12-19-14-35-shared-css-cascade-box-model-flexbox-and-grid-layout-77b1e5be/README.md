# CSS Layout Fundamentals in TypeScript

## Problem to solve
Web UI developers often struggle to predict how a component hierarchy will be sized when CSS Flexbox or Grid rules are applied. The cascade, inheritance, and layout algorithms are hidden in the browser, making debugging visual mismatches time‑consuming.

## Learning aim
Show how a tiny, pure‑TypeScript layout engine can model the CSS cascade and Flexbox row algorithm, giving developers a deterministic mental model of size calculation without a browser.

## Fundamentals
* **Cascade & inheritance** – later rules win, and children inherit unspecified values.
* **Box model** – each element has a content box; for this lesson we ignore margin, border, padding.
* **Flexbox row** – a container distributes its width among children proportionally to `flexGrow` when the children have no explicit width.

## Mental model
```
Component tree + styles -> layout engine -> name → computed width
```

## How the code works
1. **Style resolution** – a `Style` object may define `width` (number) and/or `flexGrow` (number). Missing values are `undefined`.
2. **Flex row algorithm** – `computeFlexRowLayout` receives a root element and the available container width.
   * It first resolves explicit widths; the remaining width is shared among children that have `flexGrow`.
   * The share for a child = `remaining * (child.flexGrow / totalFlexGrow)`.
3. The function returns a flat map `{[elementName]: computedWidth}` for every node in the tree.
4. The example in `src/index.ts` builds a small hierarchy and logs the result.

## Code map
* **Source** – `src/index.ts`
* **Tests** – `tests/index.test.ts`

## Evidence and sources
* MDN – Cascade and inheritance: explains why later rules win and how missing values are inherited. Used to justify the simple “last‑wins” rule in `resolveStyle`.
* MDN – Flexbox: describes the flex‑grow distribution algorithm. The implementation mirrors the specification for a row flex container.
* MDN – Grid: mentioned for context but not needed in this minimal example.

## Video storyboard
### Scene 1
**Narration**: "When a UI component tree is rendered, the browser first resolves each element's CSS rules through the cascade."
**Visual**: Sketch of a component hierarchy with overlapping style blocks, the later block highlighted.
**Code moment**: Show the `resolveStyle` function that picks the last defined property.

### Scene 2
**Narration**: "For a Flexbox row, any remaining space is split according to each child's `flexGrow` value."
**Visual**: Container bar with three children, two of them marked with flexGrow values, the remaining space shaded.
**Code moment**: Highlight the `distributeFlexGrow` section inside `computeFlexRowLayout`.

### Scene 3
**Narration**: "Running the TypeScript model gives you a deterministic map of element names to their computed widths—perfect for unit tests and debugging."
**Visual**: Terminal output of the example tree with widths.
**Code moment**: Show the `example()` call and the printed result.

## Requirements
* Node.js (>=18)
* The project already includes `tsx`, `jest`, and `ts-jest` as dev dependencies.

## Run the example
```bash
npm run start
```
The console will display a map of element names to their computed widths.

## Run the tests
```bash
npm test
```
All Jest tests should pass.

## Expected result
Running the example prints something like:
```
{ root: 800, header: 200, content: 500, sidebar: 100 }
```
The test suite verifies the same numbers for the supplied hierarchy.

## Try changing it
* Modify `flexGrow` values or add explicit `width` to a child and observe how the computed map updates.
* Extend the algorithm to support `flexDirection: column` or basic Grid sizing.
