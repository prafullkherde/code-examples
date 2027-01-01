## Problem to solve
Explain how PyTorch‑like tensors, model parameters, loss calculation and a simple optimizer work, using only the Python standard library and deterministic fixture data.

## Mental model
Think of a tensor as a nested list of numbers. Model parameters are just tensors that we can modify. A loss function measures how far predictions are from targets. An optimizer updates parameters by moving them opposite the gradient.

## Code map
- `src/example.py` – public function `train_step(data, target, weight, lr)` implements a single training step.
- `tests.py` – unit tests for valid and invalid inputs.
- `README` – this document.
- `case_study` – real‑world analogy.

## Run
```bash
python -m src.example
```
The demo runs a deterministic 3‑epoch loop and prints the loss each epoch.

## Validation
`python -m unittest tests.py` should exit with OK.

## Trade-offs
Using only the standard library keeps the example portable but sacrifices performance and many tensor utilities provided by PyTorch.

## Limitations
No GPU support, no automatic broadcasting, and only 1‑D tensors are demonstrated.

## Video storyboard
### Scene 1
**Narration:** Introduce tensors as simple numeric lists.
**Visual:** Show a list `[1, 2, 3]` turning into a "tensor".
**Code moment:** `data = [1.0, 2.0, 3.0]`
### Scene 2
**Narration:** Explain loss as squared error weighted by a parameter.
**Visual:** Diagram of `(data‑target)² * weight` summed.
**Code moment:** `loss = sum((d‑t)**2 * w for d,t,w in zip(data,target,weight))`
### Scene 3
**Narration:** Show a tiny optimizer stepping the weight down the gradient.
**Visual:** Arrow from old weight to new weight.
**Code moment:** `weight = [w - lr*2*(d‑t)*w for d,t,w in zip(data,target,weight)]`
