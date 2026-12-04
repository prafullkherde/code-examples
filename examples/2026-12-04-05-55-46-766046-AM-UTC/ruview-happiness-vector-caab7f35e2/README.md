# Happiness Vector – Mini RAG Example

## Learning aim
Teach how a simple **k‑nearest‑neighbors (kNN) search** can be used to retrieve similar vectors from a small in‑memory store.  The example shows the core idea without any network calls or external dependencies.

## Fundamentals
- A *vector* is a list of numbers that represents a datapoint (here an 8‑dimensional "happiness" vector).  
- *kNN* finds the *k* vectors in a collection that are closest to a query vector.  
- Distance is measured with Euclidean distance (the square‑root of the sum of squared differences).  
- The algorithm is O(n·d) where *n* is the number of stored vectors and *d* the dimensionality.

## How the code works
- `src/example.py` defines a `VectorStore` class that holds a list of vectors together with optional identifiers.
- The function `search_knn(query, k, store)` computes Euclidean distances from `query` to every vector in `store` and returns the *k* closest items as a list of `(id, distance, vector)` tuples sorted by distance.
- The module also provides a tiny CLI (`python -m src.example`) that demonstrates a search with a built‑in example store.

## Folder structure
```
.
├─ README.md                # This lesson description
├─ src
│   └─ example.py           # Minimal kNN implementation
├─ tests
│   ├─ __init__.py          # Makes the folder a package
│   └─ test_example.py      # Unit tests using unittest
```

## Requirements
- Python 3.11+ (standard library only)
- No network access or API keys are needed.

## Run the example
```bash
python -m src.example
```
You will see a short demonstration that searches for the three vectors closest to a *happy* reference vector.

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Expected result
```
Searching for the 3 nearest vectors to [0.8, 0.7, 0.9, 0.8, 0.6, 0.7, 0.9, 0.5] (k=3)
ID: vec1  Distance: 0.0000  Vector: [0.8, 0.7, 0.9, 0.8, 0.6, 0.7, 0.9, 0.5]
ID: vec2  Distance: 0.1414  Vector: [0.7, 0.6, 0.8, 0.7, 0.5, 0.6, 0.8, 0.4]
ID: vec3  Distance: 0.2828  Vector: [0.6, 0.5, 0.7, 0.6, 0.4, 0.5, 0.7, 0.3]
```
(The exact numbers depend on the tiny built‑in store.)

## Try changing it
- Add more vectors to the store and observe how the ranking changes.
- Switch the distance metric to Manhattan distance (sum of absolute differences).
- Increase `k` or query with a different mood vector (`neutral`, `stressed`).

---
**Upstream reference**: The original RuView *happiness‑vector* example (Python CLI that talks to a remote Seed device) lives at https://github.com/ruvnet/RuView/tree/main/examples/happiness-vector.  The teaching implementation above re‑creates only the core kNN concept in a self‑contained, network‑free form.

## Phase 1 source references
- Repository: [ruvnet/RuView](https://github.com/ruvnet/RuView)
- Selected source folder: [`examples/happiness-vector`](https://github.com/ruvnet/RuView/tree/main/examples/happiness-vector)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
