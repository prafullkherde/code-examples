# Inheritance in Python

## Learning aim
Learn how to define parent and child classes, share behavior through inheritance, and override methods in Python.

## Fundamentals
- **Class**: Blueprint for objects.
- **Superclass (parent)**: The class you inherit from.
- **Subclass (child)**: The class that inherits.
- **`super()`**: Call a method from the parent class.
- **Method overriding**: Provide a new implementation in the child.

## How the code works
`src/example.py` defines a simple `Animal` base class with a `speak` method and a `name` attribute. Two subclasses, `Dog` and `Cat`, inherit from `Animal`. Each subclass overrides `speak` to provide its own sound, while still using the shared initializer from `Animal` via `super()`.

The script creates instances of `Dog` and `Cat`, prints their names, and calls their `speak` methods to demonstrate inheritance and overriding.

## Requirements
- Python 3.12 (standard library only)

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
Buddy says: Woof!
Whiskers says: Meow!
```
Running the tests shows all tests passing:
```
test_animal_properties (tests.test_example.TestInheritance) ... ok
test_dog_speak (tests.test_example.TestInheritance) ... ok
test_cat_speak (tests.test_example.TestInheritance) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

## Try changing it
- Add a new subclass `Bird` that overrides `speak` with "Chirp!".
- Modify `Animal` to include an `age` attribute and see how it propagates.
- Remove the `super().__init__` call in a subclass and observe the error.

---

**File structure**
```
.
├── README.md
├── src
│   └── example.py
└── tests
    ├── __init__.py
    └── test_example.py
```

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/inheritance@S0FLE70szSVUPI0CDEQK7.md)
