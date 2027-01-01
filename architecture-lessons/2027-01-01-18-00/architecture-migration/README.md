## Problem to solve
Design a validator for a migration plan that consists of ordered slices. Each slice may depend on previous slices and must define a rollback step. The validator should ensure the plan is well‑formed, dependencies are satisfied, and rollback points are present.

## Mental model
Think of the plan as a directed acyclic graph where each node (slice) points to its predecessor(s). Validation walks the list, checks that every declared dependency appears earlier, and that a rollback command is provided for every slice.

## Code map
- `validate_migration_plan(plan)`: core public function
- `_check_dependencies(plan)`: internal helper
- `_check_rollback(plan)`: internal helper
- `if __name__ == '__main__'`: tiny demo using fixture data

## Run
```bash
python -m src.example
```
The demo prints "Plan is valid" or the first validation error.

## Validation
Run the unit‑test suite:
```bash
python -m unittest discover -s tests
```
All tests must pass.

## Trade-offs
* **Simplicity vs. expressiveness** – The validator only supports linear ordering with optional explicit dependencies; more complex graphs would need a full topological sort.
* **Performance** – O(n) for linear checks; acceptable for typical migration plans (tens‑of‑hundreds of slices).
* **Extensibility** – Helpers are private; adding new rule checks is straightforward.

## Limitations
* No real execution of migration or rollback commands – the validator only inspects the structure.
* Dependency names must match slice identifiers exactly; no pattern matching.
* The plan must be a list of dictionaries; other data structures are rejected.

## Video storyboard
### Scene 1
**Narration**: "We start with a migration plan – a list of steps that move a system forward while keeping a way back."
**Visual**: Sketch of a pipeline of boxes labeled Slice 1, Slice 2, … with arrows.
**Code moment**: Show the fixture `example_plan` data structure.

### Scene 2
**Narration**: "The validator walks the list, confirming each slice’s dependencies appear earlier and that a rollback command exists."
**Visual**: Highlight a slice, then a check‑mark appearing when its dependency is found.
**Code moment**: Display the `validate_migration_plan` function signature and a snippet of the dependency loop.

### Scene 3
**Narration**: "If anything is wrong, we raise a clear error; otherwise the plan is ready for execution."
**Visual**: Error message popping up for a bad plan, then a green "Plan is valid" badge for a good one.
**Code moment**: Show the `if __name__ == '__main__'` demo printing the result.
