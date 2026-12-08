# Conda Basics for Beginners

## Learning aim
Learn the fundamental concepts of Conda: environments, packages, and basic command‑line usage, without actually invoking Conda. The lesson shows how to model these ideas in pure Python.

## Fundamentals
- **Environment** – an isolated collection of packages.
- **Package** – a software library that can be installed into an environment.
- **Conda commands** – `conda create`, `conda install`, `conda list`, `conda activate`.

In real life Conda is a separate executable, but here we mimic its behaviour with simple data structures.

## How the code works
`src/example.py` defines two helpers:
1. `create_environment(name, packages)` – returns a dictionary representing an environment.
2. `list_environment(env)` – yields the package names stored in the environment.

When the script is run directly it creates a sample environment called `myenv` with three mock packages and prints a short report that looks similar to what `conda list` would show.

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
Creating environment 'myenv' with packages: numpy, pandas, matplotlib
Environment 'myenv' contains:
 - numpy
 - pandas
 - matplotlib
```
Running the tests shows all tests passing:
```
test_create_environment (tests.test_example.TestCondaExample) ... ok
test_list_environment (tests.test_example.TestCondaExample) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```

## Try changing it
- Add another package to the `sample_packages` list and rerun the example.
- Modify `create_environment` to store version strings (e.g., `numpy==1.26.0`).
- Extend `list_environment` to sort the output alphabetically.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/conda@uh67D1u-Iv5cZamRgFEJg.md)
