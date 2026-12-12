# MCP Tool Catalog Validation

## Learning aim
Teach how to **validate a Machine‑Control‑Plane (MCP) tool catalog** for Google Cloud agents.  You will learn the required schema fields, how to check constraints such as OAuth 2.0 authentication, bounded tool count, and proper JSON schema definitions, and how to return a structured validation report.

## Fundamentals
* **MCP tool catalog** – a JSON document that describes tools an agent can call.
* **Key validation rules**
  * Must contain a `registry_entry`.
  * `auth_protocol` must be exactly `"OAuth 2.0"`.
  * `error_taxonomy` must include the four required error codes.
  * The number of declared tools cannot exceed `max_tools_exposed` and must stay ≤ 20.
  * Each tool must declare an `oauth_scope`, an `input_schema` with `additionalProperties:false`, a non‑empty `required` list, and matching `properties`.
  * Mutating tools (those without `read_only:true`) must require an `idempotency_key` and set `requires_human_approval:true`.
* The validator returns a dictionary with a status, a score, a tool count, and any findings.

## How the code works
* `src/example.py` contains two public functions:
  * `validate_catalog(catalog: dict) -> dict` – runs all checks listed above and builds a list of human‑readable findings.
  * `load_and_validate(path: Path = DEFAULT_ARTIFACT) -> dict` – loads a JSON file from disk and forwards it to `validate_catalog`.
* The scoring formula mirrors the upstream example: start at 100 and subtract 15 points for each finding, never dropping below 0.
* The module is deliberately self‑contained and uses only the Python standard library.

## Folder structure
```
.
├─ README.md               # this lesson
├─ src
│   └─ example.py          # validation implementation
└─ tests
    ├─ __init__.py         # makes tests a package
    └─ test_example.py     # unit tests for the validator
```

## Requirements
* Python 3.11 or newer.
* No external packages, no network access, no API keys.

## Run the example
```bash
python -m src.example
```
If a file `outputs/mcp-tool-catalog.json` exists next to the module, the script will print the validation report as formatted JSON.

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass and report the expected findings.

## Expected result
Running the example on a correct catalog prints something like:
```json
{
  "status": "ready",
  "score": 100,
  "tool_count": 2,
  "findings": []
}
```
If the catalog is missing required pieces the `findings` list will contain explanatory strings and the `status` will be `"blocked"`.

## Try changing it
* Add a new tool without an `oauth_scope` and see the corresponding finding.
* Set `max_tools_exposed` to a value lower than the actual number of tools and observe the bound‑checking error.
* Remove `error_taxonomy` entries and watch the validator flag the missing error codes.

---
*Upstream reference*: https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/certifications/google/lessons/25-mcp-tool-contracts/code
*Selected folder*: https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/certifications/google/lessons/25-mcp-tool-contracts/code

## Phase 1 source references
- Repository: [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)
- Selected source folder: [`certifications/google/lessons/25-mcp-tool-contracts/code`](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/certifications/google/lessons/25-mcp-tool-contracts/code)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
