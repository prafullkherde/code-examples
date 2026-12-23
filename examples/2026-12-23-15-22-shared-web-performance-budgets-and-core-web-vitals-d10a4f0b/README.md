# Web Performance Budgets – A TypeScript Conceptual Model

## Problem to solve
Front‑end developers often receive vague performance goals such as “the page must be fast”. Without a concrete, measurable budget, they cannot know whether a new component or library will break the target, leading to trial‑and‑error, missed Core Web Vitals, and disappointing stakeholders.

## Learning aim
Learn how to model a **performance budget** in pure TypeScript, calculate its consumption, and decide if a UI change stays within the allowed limits. The lesson mirrors the same reasoning used by build‑time budget tools and server‑side rendering (SSR) frameworks, but runs entirely in memory.

## Fundamentals
* **Budget** – a set of numeric limits (bytes, milliseconds, layout‑shift units). 
* **Asset** – any measurable piece of a page (HTML, CSS, image, script, component render). 
* **Consumption** – the sum of an asset’s cost added to the current budget usage.
* **Pass/Fail** – the budget is *passed* when every limit stays ≤ its cap.

## Mental model
```
User request -> Budget calculator (adds assets) -> Pass/Fail result
```

## How the code works
1. **Budget** interface defines caps for `transferSize` (KB), `cpuTime` (ms), and `layoutShift` (CLS). 
2. **Asset** interface records the actual cost of a piece of UI. 
3. **BudgetTracker** class holds the caps, current usage and provides `addAsset` and `isWithinBudget` methods. 
4. Example assets (HTML, CSS, image, component) are added deterministically. 
5. The final verdict is printed (or returned) – true when all limits are respected.

## Code map
* [src/index.ts](src/index.ts)
* [tests/index.test.ts](tests/index.test.ts)

## Evidence and sources
* The definition of Core Web Vitals and why budgets matter is described at https://web.dev/articles/vitals – supports the *Problem to solve* and the choice of metrics (LCP, CLS, FID).
* MDN’s Performance API documentation https://developer.mozilla.org/en-US/docs/Web/Performance explains transfer size, CPU time and layout shift – supports the *Fundamentals* section.

## Video storyboard
### Scene 1
**Narration**: "Imagine a designer asks you to add a new hero image. How do you know if it will break the performance budget?"
**Visual**: Sketch of a page with a highlighted image placeholder and a red warning icon.
**Code moment**: Show the `Budget` definition in `src/index.ts`.

### Scene 2
**Narration**: "We create a `BudgetTracker` that adds each asset’s cost and checks the limits."
**Visual**: Animation of assets being added to a bar chart representing used vs. allowed budget.
**Code moment**: Show the `addAsset` method and a sample asset being added.

### Scene 3
**Narration**: "Run the script – it tells you whether the page stays inside the budget. Try tweaking an asset to see the verdict change."
**Visual**: Terminal output `Budget passed: true` turning into `Budget passed: false` after a change.
**Code moment**: Show the final console log in `src/index.ts`.

## Requirements
* Node.js >= 18
* The project’s `package.json` already includes `ts-node`/`tsx` runtime and Jest for testing.

## Run the example
```bash
npm run start
```
The script prints the budget verdict to the console.

## Run the tests
```bash
npm test
```
All Jest tests should pass.

## Expected result
The console output shows `Budget passed: true` because the deterministic assets stay within the caps. The test suite verifies the same outcome.

## Try changing it
Modify the `largeImage` asset’s `transferSizeKB` to a higher value (e.g., 250). Rerun the script or tests – the verdict should flip to `false`, illustrating how the budget model catches regressions.
