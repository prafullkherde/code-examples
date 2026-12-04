# Campaign idea generation

## Learning aim

Build a deterministic campaign-idea generator that validates its two inputs
before formatting them into one readable result. This lesson focuses on
input validation and string templating, not on calling an AI service.

## Fundamentals

* **Input normalization:** strip surrounding whitespace before validating
  user-provided text.
* **Guard clauses:** reject empty audience or goal values with a clear
  `ValueError` before formatting.
* **String templating:** combine validated values into a predictable campaign
  idea.
* **Unit tests:** verify normal output and each invalid-input case with
  `unittest`.

## How the code works

`src/example.py` contains a single public function **`create_campaign_idea`**. It receives two strings – a *target audience* and a set of *goals* – and returns a short, human‑readable campaign idea. The function:

1. Strips surrounding whitespace from both inputs.
2. Validates that neither argument is empty after stripping; if an argument is empty it raises a `ValueError` with a clear message.
3. Formats the idea as:

   `"Campaign for <audience>: <goals>."`

The implementation is deliberately tiny so that beginners can focus on the mechanics of a function, error handling, and testing.

## Folder structure

```
lesson/
├─ src/
│  └─ example.py        # implementation
├─ tests/
│  ├─ __init__.py       # makes tests a package
│  └─ test_example.py   # unit tests
└─ README.md            # this document
```

## Requirements

* Python **3.11** or newer (standard library only).
* No API keys, network access, or third‑party packages are required.

## Run the example

```bash
python - <<'PY'
from src.example import create_campaign_idea

idea = create_campaign_idea("young professionals", "increase brand awareness and sign‑ups")
print(idea)
PY
```

Expected output:
```
Campaign for young professionals: increase brand awareness and sign‑ups.
```

## Run the tests

```bash
python -m unittest discover -s tests
```

All tests should pass.

## Expected result

* The example script prints a single line containing the formatted campaign idea.
* The test suite reports **OK** with no failures.

## Try changing it

* Modify the string template in `create_campaign_idea` – update the README accordingly and re‑run the tests.
* Add additional validation (e.g., maximum length) and write a new test that asserts the new behavior.

---

**Upstream reference**: This teaching project is inspired by the *OpenAI Swarm Firecrawl* example in the `firecrawl/firecrawl` repository (https://github.com/firecrawl/firecrawl/tree/main/examples/openai_swarm_firecrawl). The original example orchestrates several agents and external APIs; our version extracts the core idea of generating a campaign description while staying completely self‑contained and suitable for beginners.

---

*No external API keys or network access are needed for this lesson.*

## Phase 1 source references
- Repository: [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- Selected source folder: [`examples/openai_swarm_firecrawl`](https://github.com/firecrawl/firecrawl/tree/main/examples/openai_swarm_firecrawl)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
