# List Comprehensions in Python

## Problem to solve
Developers often need to create a new list by filtering or transforming an existing iterable. Writing a `for` loop with `append` statements is verbose and error‑prone, especially for simple one‑liners. This lesson shows how to replace that pattern with a **list comprehension**, making the code shorter and more readable.

## Learning aim
Learn how to write basic and slightly advanced list comprehensions, understand their syntax, and see a concrete example that can be run and tested.

## Fundamentals
- A list comprehension has the form `[expr for item in iterable if condition]`.
- `expr` is evaluated for each `item` that satisfies the optional `if` clause.
- The result is a new list built in memory.
- They can be nested or contain multiple `for` clauses for Cartesian products.

## Mental model
```
input list -> list comprehension (filter & transform) -> result list
```

## How the code works
`src/example.py` defines a function `square_even_numbers(nums)` that:
1. Receives an iterable of integers.
2. Uses a list comprehension to keep only the even numbers and square them.
3. Returns the new list.
A `main` block demonstrates the function with a sample list and prints the result.

## Code map
- Implementation: `src/example.py`
- Tests: `tests/test_example.py`

## Evidence and sources
- Roadmap syllabus topic: *List Comprehensions* – explains the concept and why it is useful.
- No external project reference is needed for this lesson; the example is self‑contained.

## Video storyboard
### Scene 1
**Narration:** "When you need a filtered and transformed list, reach for a list comprehension."
**Visual:** Show a traditional `for` loop with `append`.
**Code moment:** Highlight the loop before replacement.

### Scene 2
**Narration:** "Replace the loop with a single line using `[expr for item in iterable if condition]`."
**Visual:** Show the list comprehension syntax.
**Code moment:** Reveal `square_even_numbers` implementation.

### Scene 3
**Narration:** "Run the script and see the concise output."
**Visual:** Terminal output displaying the result list.
**Code moment:** Show the `if __name__ == "__main__"` block execution.

## Requirements
- Python 3.12 or newer.
- No external libraries.

## Run the example
```bash
python src/example.py
```
**Expected output:**
```
Original list: [1, 2, 3, 4, 5, 6]
Even numbers squared: [4, 16, 36]
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
**Expected result:** All tests pass.

## Expected result
The script prints the original list and the list of even numbers squared. The unit test confirms that the function works for typical cases, empty input, and negative numbers.

## Try changing it
- Modify the comprehension to keep odd numbers instead of even.
- Add a second `for` clause to produce a list of tuples `(x, y)` for two input lists.
- Experiment with a comprehension that produces a set (`{...}`) or a dictionary (`{key: value for ...}`).

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/list-comprehensions@4gtmtYWYRWqwLdZRL0XMg.md)
- Related project catalog reference: [selected project](https://realpython.com/blog/python/rethink-flask-a-simple-todo-list-powered-by-flask-and-rethinkdb/)
