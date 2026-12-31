## Problem to solve
Given a Kubernetes Ingress resource represented as a Python dictionary, extract the list of hostnames defined in its rules.

## Mental model
An Ingress spec contains a list under `spec.rules`. Each rule may have a `host` key. We iterate safely, ignoring malformed entries.

## Code map
- `src/example.py` – public function `extract_hosts(ingress: dict) -> list[str]`
- `tests.py` – unit tests for valid and invalid inputs

## Run
```bash
python -m src.example
```

## Validation
Run the test suite:
```bash
python -m unittest discover -v
```

## Trade-offs
* Simple iteration – O(n) where n is number of rules.
* No external schema validation – keeps stdlib only.

## Limitations
* Expects a dict shaped like a typical Ingress; deep validation is omitted.
* Only extracts top‑level `host` strings; no support for wildcards or regex.

## Video storyboard
### Scene 1
**Narration:** "We need to pull hostnames out of an Ingress definition."
**Visual:** Diagram of an Ingress YAML turning into a Python dict.
**Code moment:** `ingress = {"spec": {"rules": [{"host": "example.com"}]}}`
### Scene 2
**Narration:** "Our function walks the rules and collects hosts."
**Visual:** Flowchart showing iteration over `spec.rules`.
**Code moment:** `def extract_hosts(ingress): ...`
### Scene 3
**Narration:** "Running the demo prints the host list."
**Visual:** Terminal output.
**Code moment:** `print(extract_hosts(ingress))`
