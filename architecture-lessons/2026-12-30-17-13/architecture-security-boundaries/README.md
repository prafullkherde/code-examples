## Problem to solve
Identify whether a data flow between two components respects defined security and trust boundaries.

## Mental model
Think of a system as a graph of zones (e.g., "public", "dmz", "internal"). A flow is allowed only if the source zone is trusted to communicate with the destination zone according to a trust map.

## Code map
- `src/example.py` – public function `is_trusted_flow` and a demo block.
- `tests/test_example.py` – unit tests covering allowed and disallowed flows.

## Run
```bash
python -m src.example
python -m unittest discover -s tests
```

## Validation
The demo prints `True` for a trusted flow and `False` otherwise. Unit tests assert the same behaviour.

## Trade-offs
The model is simple and static; it does not handle dynamic policies, role‑based access, or encryption details.

## Limitations
Only string identifiers are supported; complex attribute‑based policies are out of scope.

## Video storyboard
### Scene 1
**Narration:** "We start with a web client in the public zone wanting to reach a database in the internal zone."
**Visual:** Diagram showing three zones: Public → DMZ → Internal.
**Code moment:** `trust_map = {"public": ["dmz"], "dmz": ["internal"]}`
### Scene 2
**Narration:** "Our function checks the map to see if the path is allowed."
**Visual:** Highlight the arrow from public to dmz and then dmz to internal.
**Code moment:** `is_trusted_flow("public", "internal", trust_map)`
### Scene 3
**Narration:** "The result tells us the flow is not directly trusted, prompting us to add a gateway or redesign."
**Visual:** Red X on the direct arrow, green check on the two‑step path.
**Code moment:** `print(is_trusted_flow("public", "internal", trust_map))  # False`
