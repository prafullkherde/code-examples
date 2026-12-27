# pyproject.toml Basics

## Problem to solve
Developers often need a reliable way to read project metadata (like name and version) from a **pyproject.toml** file at runtime, but they end up hard‑coding these values or parsing the file manually with error‑prone string operations.

## Learning aim
Learn how to safely read and interpret a `pyproject.toml` file using the Python standard library (`tomllib`) and expose the data through a tiny helper function.

## Fundamentals
- **TOML** (Tom's Obvious Minimal Language) is a simple, human‑readable format for configuration files.
- Python 3.11+ includes `tomllib` for parsing TOML files.
- A typical `pyproject.toml` contains a `[project]` table with fields like `name` and `version`.

## Mental model
```
pyproject.toml (file) -> tomllib.parse() -> dict representation -> helper function -> name & version
```

## How the code works
1. `src/example.py` defines a tiny string that mimics a real `pyproject.toml`.
2. `load_project_metadata()` uses `tomllib.loads` to turn the TOML string into a Python dictionary.
3. The function returns a tuple `(name, version)` extracted from the `[project]` table.
4. The module prints the values when run as a script.

## Code map
- **Implementation**: `src/example.py` – contains `load_project_metadata()` and a demo `__main__` block.
- **Tests**: `tests/test_example.py` – verifies that the function returns the expected name and version.

## Evidence and sources
- Roadmap syllabus topic: *pyproject.toml* – describes the purpose of the file and its typical fields. This lesson shows a concrete way to read those fields.

## Video storyboard
### Scene 1
- **Narration**: "We often need project metadata at runtime, but manually parsing TOML is risky."
- **Visual**: Show a simple `pyproject.toml` snippet on screen.
- **Code moment**: Highlight the `PYPROJECT_TOML` string in `example.py`.

### Scene 2
- **Narration**: "Python's standard library gives us `tomllib` to safely parse TOML."
- **Visual**: Zoom into the `load_project_metadata` function.
- **Code moment**: Show the call to `tomllib.loads` and extraction of `name` and `version`.

### Scene 3
- **Narration**: "Running the script prints the metadata, and our unit test confirms it works."
- **Visual**: Terminal output of `python src/example.py` and test run.
- **Code moment**: Display the `if __name__ == "__main__"` block and the test assertion.

## Requirements
- Python 3.12 (or any 3.11+)
- No external dependencies

## Run the example
```bash
python src/example.py
```
Expected output:
```
Project name: example-project
Project version: 0.1.0
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
All tests pass (`OK`) and the example script prints the correct metadata.

## Try changing it
- Modify the `PYPROJECT_TOML` string to add a new field, e.g., `description`, and extend `load_project_metadata` to return it.
- Change the version number and re‑run the script and tests to see the impact.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/pyprojecttoml@GHKAY9gOykEbxkEeR30wL.md)
