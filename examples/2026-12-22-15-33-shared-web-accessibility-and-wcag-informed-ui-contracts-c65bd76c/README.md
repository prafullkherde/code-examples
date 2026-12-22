# Web Accessibility Contract in TypeScript

## Problem to solve
UI developers often forget to expose keyboard‑friendly, screen‑reader‑ready information (ARIA label, role, disabled state, focus outline) which leads to inaccessible components and failing WCAG audits.

## Learning aim
Learn how to express accessibility requirements as a pure TypeScript model that can be shared between any rendering layer (Angular, React, SSR, federated micro‑frontends) without importing a UI framework.

## Fundamentals
* **ARIA attributes** – `aria-label`, `role`, `aria-disabled`, `tabIndex`.
* **WCAG 2.1** – Success Criteria 1.4.3 Contrast, 2.4.3 Focus Order, 2.4.7 Focus Visible.
* **Observable UI contract** – a deterministic function that maps component props to a plain object describing the accessible output.

## Mental model
```
ComponentProps -> AccessibilityEngine -> AccessibleDescription
```
*Input* → *concept* → *result*

## How the code works
1. `ComponentProps` defines the data a UI component receives.
2. `computeAccessibility` inspects the props and builds an `AccessibleDescription` containing the ARIA attributes and a flag indicating if the element should be focusable.
3. The function is pure – no DOM, no framework, making it safe for SSR, federation, or unit testing.
4. Tests assert that the description matches WCAG expectations for various prop combinations.

## Code map
- [src/index.ts](src/index.ts)
- [tests/index.test.ts](tests/index.test.ts)

## Evidence and sources
* https://www.w3.org/WAI/standards-guidelines/wcag/ – supports the claim that missing ARIA leads to accessibility failures (Problem to solve).
* https://developer.mozilla.org/en-US/docs/Web/Accessibility – provides the list of required ARIA attributes (Fundamentals, Learning aim).

## Video storyboard
### Scene 1
**Narration**: "When a button is disabled we must tell assistive tech and remove it from the tab order."
**Visual**: Show a simple button spec with `disabled: true`.
**Code moment**: Highlight `if (props.disabled) { description.ariaDisabled = true; description.tabIndex = -1; }`

### Scene 2
**Narration**: "If a custom element does not have a native role we assign one explicitly."
**Visual**: Diagram of a `<div>` acting as a button.
**Code moment**: Highlight `description.role = props.role ?? 'button';`

### Scene 3
**Narration**: "Running the unit test proves the contract produces the correct ARIA map."
**Visual**: Jest output showing passed tests.
**Code moment**: Highlight the expectation in `index.test.ts`.

## Requirements
* Node 20+ with the provided `package.json`.
* No additional runtime dependencies – pure TypeScript only.

## Run the example
```bash
npm run start
```
The script prints the accessibility description for a sample component.

## Run the tests
```bash
npm test
```
All Jest tests should pass.

## Expected result
The console prints an object like `{ role: 'button', ariaLabel: 'Submit', ariaDisabled: true, tabIndex: -1 }` and the test suite reports **0 failures**.

## Try changing it
* Toggle `disabled` to `false` and observe `ariaDisabled` become `undefined` and `tabIndex` become `0`.
* Supply a custom `role` such as `'switch'` and see the output reflect it.
