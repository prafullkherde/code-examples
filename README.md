# Code examples

Small, well-documented, tested code examples built from daily repository
discoveries. Every date folder contains one focused implementation with a
detailed learning README, runnable source, tests, and source metadata.

## How these examples are created

This repository is the output of a two-phase daily workflow maintained in
[`prafullkherde/code-example-repo-tracker-and-impl`](https://github.com/prafullkherde/code-example-repo-tracker-and-impl):

1. [`repo-finder/`](https://github.com/prafullkherde/code-example-repo-tracker-and-impl/tree/main/repo-finder)
   discovers and ranks small, focused upstream examples and publishes a
   machine-readable report.
2. [`repo-example-impl/`](https://github.com/prafullkherde/code-example-repo-tracker-and-impl/tree/main/repo-example-impl)
   reads that report, studies the selected concept, and creates an original
   Python lesson with instructions and tests. The workflow publishes a lesson
   here only after its tests pass.

The [tracker repository README](https://github.com/prafullkherde/code-example-repo-tracker-and-impl#daily-code-example-learning-project)
explains the full workflow, requirements, secrets, and how to run both Actions
manually. Each example's `source.json` and README link back to its upstream
discovery.

## Daily examples

- [2026-12-03 — Tool calling: connect a model response to a safe local function (L3 - LLM application basics)](examples/2026-12-03/openai-cookbook-model-selection-guide/README.md)

## Folder structure

```text
examples/
└── YYYY-MM-DD/
    └── <repository-and-concept>/
        ├── README.md
        ├── source.json
        ├── src/
        │   └── example.py
        └── tests/
            └── test_example.py
```
- [2026-12-04 — Log Parser (L5 - Systems languages)](examples/2026-12-04/learngo-log-parser/README.md)
