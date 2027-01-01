## Problem
A product team needs to ensure every regulatory requirement is verified before release.

## Context
They maintain a lightweight spreadsheet where each row records a requirement ID and the result of its verification check.

## Decision
Adopt a small Python helper that scans the sheet, lists any missing requirements, and highlights failed checks.

## Implementation
Used the `evaluate_matrix` function from `src/example.py`. The required list comes from the compliance checklist; the matrix is exported as a list of dicts.

## Validation
Running the helper on sample data produced:
```
Uncovered: ['REQ-4']
Failed: ['REQ-2']
```
Unit tests confirm the logic for covered, uncovered, and failing rows.

## Trade-offs
Very low overhead and no external dependencies, but it only handles flat lists and simple pass/fail status.

## Limitations
No support for multi‑step gates, owner tracking, or persistence; suited for demos and small projects only.
