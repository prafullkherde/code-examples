## Problem to solve
Create a tiny utility that summarizes a Kubernetes Deployment specification given only the replica count and container image. It should validate inputs and return a plain Python dictionary that could be used to render a simple Deployment manifest.

## Mental model
Think of a Deployment as a pair of settings: how many pod replicas you want, and which container image those pods run. The function just bundles those two pieces of data after checking they look sane.

## Code map
- **src/example.py** – public function `summarize_deployment(replica_count, image)` with a demo block.
- **tests/test_example.py** – unit tests covering valid and invalid inputs.

## Run
```bash
python -m src.example
```
The demo prints a sample dictionary.

## Validation
Run the unittest suite:
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Trade-offs
- Very small scope – only two fields, no full manifest generation.
- Strict type checking prevents silent bugs but limits flexibility (e.g., accepting strings for numbers).

## Limitations
- No support for additional Deployment fields (labels, selectors, etc.).
- Does not interact with a real Kubernetes cluster.

## Video storyboard
### Scene 1
**Narration:** "We often need a quick way to verify the core of a Deployment – replicas and image." 
**Visual:** Text editor showing the function signature.
**Code moment:** Highlight `def summarize_deployment(replica_count, image):`.
### Scene 2
**Narration:** "The function checks that replicas is a non‑negative integer and image is a non‑empty string." 
**Visual:** Inline validation code with `raise ValueError`.
**Code moment:** Highlight the `if not isinstance(...): raise ValueError` blocks.
### Scene 3
**Narration:** "When inputs are valid, it returns a clean dictionary ready for templating." 
**Visual:** Console output of the demo printing the dictionary.
**Code moment:** Show `print(summarize_deployment(3, "nginx:latest"))`.
