## Problem to solve
Explain how Docker Compose defines service and network boundaries and provide a Python helper that checks whether a given service is attached only to a specific network.

## Mental model
Docker Compose files are YAML dictionaries. At the top level there are `services` and `networks`. Each service can list the networks it connects to. If a service lists exactly one network and it matches the target, it is considered isolated to that network.

## Code map
- `src/example.py` – public function `is_service_isolated(compose, service, network)` and a demo block.
- `tests/test_example.py` – unit tests covering valid and invalid cases.

## Run
```bash
python -m src.example
``` 
Runs the demonstration.

## Validation
Run the test suite:
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Trade-offs
The helper works with in‑memory Python dicts only; it does not parse YAML files or validate full Compose schemas. It is lightweight and safe for teaching purposes.

## Limitations
- No support for external networks or complex network configurations.
- Only exact string matches are considered.
- Requires the caller to provide a correctly structured dict.

## Video storyboard
### Scene 1
**Narration**: "Docker Compose groups services and networks in a single file."
**Visual**: Show a simple `docker-compose.yml` snippet with one service and one network.
**Code moment**: `compose = {"services": {"web": {"networks": ["frontend"]}}, "networks": {"frontend": {}}}`
### Scene 2
**Narration**: "Our helper checks if a service is attached only to a specific network."
**Visual**: Highlight the function signature and its logic flow.
**Code moment**: `def is_service_isolated(compose, service, network): ...`
### Scene 3
**Narration**: "Running the demo shows true for an isolated service and false otherwise."
**Visual**: Terminal output of the demo.
**Code moment**: `print(is_service_isolated(compose, "web", "frontend"))  # True`
