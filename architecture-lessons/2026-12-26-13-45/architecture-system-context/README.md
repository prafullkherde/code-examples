## Problem to solve
We need a lightweight way to represent a C4 system context diagram in code: list actors, external systems, and the primary software system, then describe their relationships without hidden dependencies.

## Mental model
Think of the diagram as a simple graph: nodes are actors or systems, edges are directed relationships ("uses", "provides", etc.). Each node has an owner (team or company) that defines the boundary.

## Code map
- `src/example.py` – defines `Actor`, `System`, and `Context` classes and the public function `describe_context`.
- `tests/test_example.py` – unit tests for the public function.
- `case_study.md` – a concrete scenario applying the code.

## Run
```bash
python -m src.example
```

## Validation
Run the test suite:
```bash
python -m unittest discover -s tests
```
All tests must pass.

## Trade-offs
- **Pros**: No external dependencies, easy to extend, deterministic output.
- **Cons**: Limited visualisation (text only), manual relationship management, not a full C4 tool.

## Limitations
Only supports a single level of context (actors and one container system). No diagram generation, no persistence.

## Video storyboard
### Scene 1
**Narration:** "When architects start a new project, the first step is to map who interacts with the system."
**Visual:** Sketch of people and boxes labeled "Actor" and "System".
**Code moment:** Show creation of `Actor` and `System` objects.
### Scene 2
**Narration:** "We then connect them with clear relationships, making ownership boundaries explicit."
**Visual:** Arrows between the boxes with labels like "uses".
**Code moment:** Call `describe_context` and print the result.
### Scene 3
**Narration:** "Running the script yields a deterministic textual diagram you can embed in documentation."
**Visual:** Terminal output with the description.
**Code moment:** The `if __name__ == '__main__'` block execution.
