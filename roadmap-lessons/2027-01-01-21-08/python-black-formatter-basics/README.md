# Black Formatter Basics

## Problem to solve
Developers spend time debating code style and fixing inconsistent formatting, which slows down code reviews and introduces unnecessary noise.

## Learning aim
Learn how a code formatter like **Black** can automate styling decisions, producing a uniform codebase with a single command.

## Fundamentals
- Black formats Python code to a deterministic style.
- It removes the need for manual spacing, line‑break, and quote decisions.
- The tool is opinionated; you accept its defaults for consistency.

## Mental model
```
Unformatted source code -> Black formatter -> Consistently formatted code
```

## How the code works
The example provides a tiny mock of Black's behavior. `format_code` receives a string containing Python code with irregular spacing and returns a cleaned‑up version that follows Black's default style (e.g., using double quotes, proper indentation, and line breaks). This demonstrates the *input → concept → result* flow without requiring the real Black package.

## Code map
- **src/example.py** – contains the `format_code` function and a runnable demo.
- **tests/test_example.py** – unit tests that verify the formatting output.

## Evidence and sources
- Roadmap topic: [Black formatter description](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/black@DS6nuAUhUYcqiJDmQisKM.md) – explains why developers adopt Black to avoid style debates.

## Video storyboard
### Scene 1
**Narration**: "Meet Alice, who spends minutes fixing spaces and line lengths in every pull request."
**Visual**: A split‑screen showing Alice editing code on the left and a growing list of style comments on the right.
**Code moment**: Show `example.py` with a raw multi‑line string containing messy code.

### Scene 2
**Narration**: "She runs the Black formatter and the code instantly becomes clean and consistent."
**Visual**: Terminal animation running `python src/example.py` and the output switching to the formatted version.
**Code moment**: Highlight the call to `format_code` and the printed result.

### Scene 3
**Narration**: "Now her team reviews logic, not formatting, and merges faster."
**Visual**: A happy team approving a pull request with a single comment.
**Code moment**: Show the unit test passing, confirming the formatter works as expected.

## Requirements
- Python 3.12 (standard library only)

## Run the example
```bash
python src/example.py
```
Expected output:
```
Formatted code:
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
Expected result: all tests pass.

## Expected result
Running the script prints the neatly formatted function, and the unit tests confirm the output matches the expected formatting.

## Try changing it
- Modify the input string in `example.py` to include other style issues (e.g., single quotes, extra spaces) and observe the same `format_code` logic normalising them.
- Extend `format_code` to handle simple PEP 8 line‑length wrapping.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/black@DS6nuAUhUYcqiJDmQisKM.md)
