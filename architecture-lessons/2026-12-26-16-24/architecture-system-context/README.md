## Problem to solve
Explain how to model a system's context, its actors, and container boundaries using the C4 model in a simple, deterministic way.

## Mental model
The C4 model breaks a software landscape into layers: **System Context**, **Container**, **Component**, and **Code**. For this lesson we focus on the first two layers. Actors (people or systems) interact with the primary system, which is decomposed into containers (e.g., web app, database). Ownership boundaries are represented by explicit relationships.

## Code map
- `src/example.py` – public function `summarize_context` and a demo block.
- `tests/test_example.py` – unit tests using `unittest`.

## Run
```bash
python -m src.example
```

## Validation
The test suite asserts that the summary correctly lists actors, containers, and their relationships.

## Trade-offs
*Pros*: No external dependencies, fully deterministic, easy to extend.
*Cons*: Simplified model; real‑world diagrams need visual tools.

## Limitations
Only static data is supported; dynamic discovery of actors or containers is out of scope.

## Video storyboard
### Scene 1
**Narration**: "We start with a blank canvas and introduce the system context – the main software and its surrounding actors."
**Visual**: Sketch of a box labeled *MainSystem* with arrows to *User* and *ExternalAPI*.
**Code moment**: `data = {...}` fixture definition.
### Scene 2
**Narration**: "Next we break the system into containers, showing where each piece lives and who owns it."
**Visual**: The *MainSystem* box split into *WebApp* and *Database* containers.
**Code moment**: Call to `summarize_context(data)` and print output.
### Scene 3
**Narration**: "Finally we run the automated tests that confirm our model is accurate."
**Visual**: Terminal window showing `unittest` green dots.
**Code moment**: Execution of `python -m unittest discover`.
