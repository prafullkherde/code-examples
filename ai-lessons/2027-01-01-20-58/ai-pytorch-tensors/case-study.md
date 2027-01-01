Problem
A simple regression model must learn to predict a target value from a single feature, but we cannot rely on external libraries.

Context
In many production systems, only the Python standard library is available (e.g., embedded devices). We need a deterministic, testable training loop that mimics the core ideas of tensor operations, loss computation and gradient descent.

Decision
Implement tensors as plain lists, compute a weighted mean‑squared error manually, and update a single parameter vector with stochastic gradient descent. Use fixture data so the behavior is reproducible.

Implementation
See `src/example.py`. The `train_step` function validates inputs, computes loss = Σ((data‑target)^2 * weight), derives the gradient w.r.t. the weight (which is simply the squared error), and returns the updated weight using a learning‑rate step.

Validation
The unit tests in `tests.py` check correct loss values, proper weight updates, and that invalid inputs raise appropriate exceptions. Running the demo prints a decreasing loss over three epochs, confirming the optimizer works.

Trade-offs
* Pros: No external dependencies, fully deterministic, easy to reason about.
* Cons: Limited to 1‑D tensors, no broadcasting, no GPU acceleration, and manual gradient calculation is error‑prone for larger models.

Limitations
Only demonstrates a single‑parameter update; extending to multi‑layer neural networks would require additional code for back‑propagation and more sophisticated tensor handling.
