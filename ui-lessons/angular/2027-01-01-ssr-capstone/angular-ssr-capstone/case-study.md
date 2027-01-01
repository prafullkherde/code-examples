# Case study

## Problem

The existing UI catalog can explain SSR boundaries with framework-free models,
but learners also need one runnable application that exercises the actual
Angular server renderer.

## Decision

Use Angular's standalone application model, `@angular/ssr`, and the generated
Node request handler. Keep the example to one route and one explicit
browser-only boundary.

## Validation

- Angular's production build compiles both browser and server bundles.
- The component test checks the rendered lesson heading.
- The README provides a command to run the Node SSR server locally.

## Trade-offs

The example has more dependencies and a slower install than a conceptual
TypeScript lesson. That cost is intentional because framework behavior is the
learning objective.

## Limitations

This capstone does not cover routing, streaming, data prefetching, deployment,
or production performance budgets.
