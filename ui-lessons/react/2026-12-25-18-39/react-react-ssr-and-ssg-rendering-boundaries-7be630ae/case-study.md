# Case study: React SSR and SSG Rendering Boundaries

## Problem

UI teams need a small, observable way to understand React SSR and SSG rendering boundaries before adopting the pattern in a larger application.

## Context

This lesson uses a deterministic TypeScript model. Its intended outcome is: Compare server-rendered, statically generated, and client-only React output.

## Decision

Use a framework-free model with explicit inputs, outputs, and tests so the concept can be inspected without browser, network, or provider state.

## Implementation

See the linked README code map, implementation source, and focused tests.

## Validation

The lesson is type-checked, tested, and smoke-run by the publishing workflow before it is recorded as covered.

## Trade-offs

The small model improves determinism and reviewability, but omits framework runtime behavior and browser integration.

## Limitations

This is a conceptual or production-inspired learning example, not evidence of a production deployment or complete framework mastery.
