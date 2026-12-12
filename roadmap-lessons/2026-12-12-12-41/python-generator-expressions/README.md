# Generator Expressions

## Learning aim
Learn what generator expressions are, how they differ from list comprehensions, and how to use them to process data efficiently.

## Fundamentals
- A generator expression looks like a list comprehension but uses parentheses `()` instead of brackets `[]`.
- It returns a generator object that produces items lazily, one at a time.
- Useful for large sequences where you want to avoid storing the whole result in memory.

## How the code works
The example script (`src/example.py`) demonstrates three common scenarios:
1. **Summing squares** of numbers 0‑9 using a generator expression.
2. **Filtering** a list of words to those longer than three characters, again lazily.
3. **Iterating** over a generator expression directly in a `for` loop.

Each case prints the result so you can see the output immediately.

## Requirements
Python 3.12 (standard library only).

## Run the example
```bash
python src/example.py
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
Running the example prints:
```
Sum of squares (0-9): 285
Long words: ['hello', 'generator', 'expressions']
First three numbers from generator: 0 1 2
```
All unit tests should pass:
```
test_sum_of_squares ... ok
test_long_words_filter ... ok
test_first_three ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s
OK
```

## Try changing it
- Change the range in `sum_of_squares` to a larger number and observe that memory usage stays low.
- Modify the filter condition to keep words that start with the letter `'e'`.
- Replace the generator expression with a list comprehension and notice the difference in type (`list` vs `generator`).

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/generator-expressions@jnLIVRrWxcX3yq3Op91Vr.md)
- Related project catalog reference: [selected project](https://medium.freecodecamp.org/building-an-image-caption-generator-with-deep-learning-in-tensorflow-a142722e9b1f)
