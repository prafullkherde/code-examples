## Problem to solve
In a micro‑service architecture, teams often define *contexts* (domains) that own specific data and behaviour. Accidental coupling occurs when a context depends on another without an explicit contract, or when ownership of a piece of data is ambiguous. We need a tiny utility that validates a *context map* and rejects ambiguous ownership and undeclared dependencies.

## Mental model
Think of each context as a named box. Every data entity must be owned by exactly one box, and any relationship between two boxes must be declared explicitly. The validator walks the map, checks that every referenced context exists, and that each entity has a single owner.

## Code map
- `src/example.py` – public function `validate_context_map(map_data: dict) -> bool` and a small demo under `if __name__ == '__main__'`.
- `tests/test_example.py` – unittest suite exercising valid and invalid maps.

## Run
```bash
python -m src.example
```
Runs the demo which prints `Valid` for a correct map and `Invalid` for a broken one.

## Validation
`python -m unittest discover -s tests`
All tests must pass.

## Trade-offs
The validator is deliberately simple: it only checks ownership and declared dependencies, not versioning, runtime compatibility, or circular references. Extending it is straightforward – just add more rules.

## Limitations
Only in‑memory dictionaries are supported; the function does not read files or network resources. It also assumes a flat list of contexts and relations.

## Video storyboard
### Scene 1
**Narration**: "When teams build services, they must agree who owns each piece of data."
**Visual**: Sketch of two boxes labeled `Order` and `Customer` with a data item `address` floating ambiguously between them.
**Code moment**: Show the `invalid_map` fixture where `address` has no owner.
### Scene 2
**Narration**: "Our validator scans the map and flags missing owners or unknown contexts."
**Visual**: The validator highlighted, walking through the map and marking errors.
**Code moment**: Show `validate_context_map(invalid_map)` returning `False`.
### Scene 3
**Narration**: "A correct map passes validation, giving teams confidence in their contracts."
**Visual**: Clean diagram with each data item inside a single box and arrows for declared relationships.
**Code moment**: Show `validate_context_map(valid_map)` returning `True`.
