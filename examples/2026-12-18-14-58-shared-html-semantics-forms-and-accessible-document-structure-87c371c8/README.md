# Semantic Form Builder Lesson

## Problem to solve
UI developers often write forms using generic `<div>` and `<span>` elements, losing the built‑in semantics and accessibility benefits of proper HTML tags. This leads to poor keyboard navigation, screen‑reader support, and higher maintenance.

## Learning aim
Understand how to model semantic HTML elements in TypeScript, compose them into a form, and verify the generated markup preserves accessibility semantics.

## Fundamentals
- **Semantic tags** (`<form>`, `<label>`, `<input>`, `<button>`) convey meaning to browsers and assistive technologies.
- **`for`/`id` linkage** connects a label to its control.
- A simple in‑memory renderer can produce the markup string without a DOM.

## Mental model
```
User input -> SemanticElement model -> Rendered HTML string (accessible markup)
```

## How the code works
1. `ElementNode` class represents any HTML element with a tag, attributes, and children.
2. Helper functions (`form`, `label`, `input`, `button`) create specific elements with correct attributes.
3. `buildLoginForm()` composes a login form using those helpers, ensuring each `<label>` is linked to its `<input>` via matching `for`/`id`.
4. The `render()` method walks the tree and produces a formatted HTML string.

## Code map
- **src/index.ts** – implementation of the element model, helpers, and `buildLoginForm`.
- **tests/index.test.ts** – Jest tests that type‑check the output and verify accessibility attributes.

## Evidence and sources
- MDN Semantics guide – confirms that using proper tags improves accessibility (supports the problem statement).
- MDN Forms guide – details required attributes for label/input association (supports the solution claim).
- W3C Accessibility Intro – explains why keyboard and AT support matters (supports the learning aim).

## Video storyboard
### Scene 1
**Narration**: "We start with a common pain: developers use generic containers for forms, losing built‑in accessibility."
**Visual**: Sketch of a form built with `<div>` elements, highlighted with warning icons.
**Code moment**: Show a snippet of a naïve form model using generic `ElementNode('div')`.

### Scene 2
**Narration**: "Now we introduce a typed model that uses semantic tags and links labels to inputs."
**Visual**: Diagram of the `ElementNode` class with arrows to `label`, `input`, `form` helpers.
**Code moment**: Display the `label` and `input` helper definitions with `for`/`id` handling.

### Scene 3
**Narration**: "Finally we render the form and run tests that confirm the markup is accessible."
**Visual**: Terminal output showing the rendered HTML and passing test results.
**Code moment**: Show the `buildLoginForm` composition and a test asserting the `for` attribute matches the input `id`.

## Requirements
- Node.js 18+
- `tsx`, `jest`, `ts-jest` (provided by the package contract)

## Run the example
```bash
npm run start
```
This executes `src/index.ts` and prints the rendered form markup.

## Run the tests
```bash
npm test
```
All tests should pass.

## Expected result
The console prints a nicely indented HTML form:
```html
<form>
  <label for="username">Username</label>
  <input id="username" type="text" />
  <label for="password">Password</label>
  <input id="password" type="password" />
  <button type="submit">Login</button>
</form>
```
The Jest test confirms that each `<label>` `for` attribute matches the corresponding `<input>` `id`.

## Try changing it
- Add another field (e.g., email) and ensure the pattern repeats.
- Change the button text and see the rendered output update.
- Introduce an invalid `for`/`id` mismatch and watch the test fail.
