## Problem to solve
Create a tiny utility that builds a Docker image tag from a repository name and a version string, enforcing simple validation rules.

## Mental model
A Docker tag is just the repository name, a colon, and a version. The repository name must be non‑empty and contain only letters, digits, underscores or dashes. The version must look like X.Y where X and Y are integers.

## Code map
- `src/example.py` – public function `make_tag(name, version)` and a demo block.
- `tests/test_example.py` – unit tests for valid and invalid inputs.

## Run
```bash
python -m src.example
```

## Validation
Run the test suite:
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Trade-offs
* Very strict validation – real Docker tags allow more characters; we keep the rules simple for teaching.
* No external dependencies – only the standard library `re` is used.

## Limitations
* Does not handle complex tags like `repo:latest` or digests.
* No filesystem or network interaction – purely in‑memory string handling.

## Video storyboard
### Scene 1
**Narration**: "We need a reliable way to create Docker image tags without typing errors."
**Visual**: Sketch of a Docker logo with a tag label.
**Code moment**: Show the function signature `def make_tag(name, version):`.
### Scene 2
**Narration**: "We validate the name and version with regular expressions."
**Visual**: Highlighted regex patterns on screen.
**Code moment**: Display the `re.fullmatch` checks.
### Scene 3
**Narration**: "When the input is correct we return `name:version`; otherwise we raise a ValueError."
**Visual**: Demo in a terminal, showing both success and error cases.
**Code moment**: Show the final return statement and the exception raise.
