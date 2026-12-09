# Basic Syntax in Python

## Learning aim
Teach beginners the core elements of Python syntax: indentation, statements, comments, variables, and simple control flow.

## Fundamentals
- **Indentation** replaces braces and defines code blocks.
- **Statements** end at a newline; no semicolons needed.
- **Comments** start with `#`.
- **Variables** are created by assignment, no type declaration.
- **Control flow** uses `if`, `for`, and `while` with a colon and indented block.

## How the code works
The example script defines a function `greet(name)` that prints a friendly message. It then demonstrates:
1. Variable assignment.
2. A simple `if` statement.
3. A `for` loop iterating over a list.
4. Inline comments explaining each step.

## Requirements
- Python 3.12 (or any recent 3.x version)
- No external libraries needed

## Run the example
```bash
python src/example.py
```
You should see output similar to:
```
Hello, Alice!
Alice is a developer.
Numbers: 0 1 2 3 4 
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
All tests should pass.

## Expected result
The script runs without error and prints the three lines shown above. The test suite confirms that `greet` returns the correct string and that the loop produces the expected sequence.

## Try changing it
- Modify the `name` variable to another name.
- Add another item to the `numbers` list and observe the output.
- Change the condition in the `if` statement to see different messages.

---

**Note:** This lesson focuses solely on basic Python syntax and does not depend on any external project.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/basic-syntax@6xRncUs3_vxVbDur567QA.md)
