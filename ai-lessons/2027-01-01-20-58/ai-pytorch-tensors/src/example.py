# src/example.py
"""A minimal, deterministic training‑step example using only the Python standard library.

Public API
----------
train_step(data, target, weight, lr)
    Perform one step of gradient descent on a single‑dimensional tensor.
    Returns a tuple (loss, new_weight).
"""
from __future__ import annotations
from typing import List, Tuple

def _validate_tensor(name: str, tensor: List[float]) -> None:
    if not isinstance(tensor, list):
        raise TypeError(f"{name} must be a list of numbers")
    for i, v in enumerate(tensor):
        if not isinstance(v, (int, float)):
            raise TypeError(f"{name}[{i}] is not a number")

def train_step(data: List[float], target: List[float], weight: List[float], lr: float) -> Tuple[float, List[float]]:
    """Execute a single deterministic training step.

    Parameters
    ----------
    data, target, weight:
        Lists of equal length representing the input tensor, ground‑truth tensor, and
        model‑parameter tensor respectively.
    lr:
        Learning rate (positive float).

    Returns
    -------
    loss: float
        Sum of weighted squared errors.
    new_weight: List[float]
        Updated weight after a gradient‑descent step.
    """
    # Basic validation
    for name, tensor in (('data', data), ('target', target), ('weight', weight)):
        _validate_tensor(name, tensor)
    if not isinstance(lr, (int, float)):
        raise TypeError("lr must be a number")
    if lr <= 0:
        raise ValueError("lr must be positive")
    if not (len(data) == len(target) == len(weight)):
        raise ValueError("data, target and weight must have the same length")

    # Compute loss = Σ ((data - target)^2 * weight)
    loss = 0.0
    grads = []  # dLoss/dWeight = (data - target)^2
    for d, t, w in zip(data, target, weight):
        diff = d - t
        sq = diff * diff
        loss += sq * w
        grads.append(sq)

    # Simple SGD update: weight = weight - lr * grad
    new_weight = [w - lr * g for w, g in zip(weight, grads)]
    return loss, new_weight

if __name__ == "__main__":
    # Deterministic demo with fixture data
    data = [1.0, 2.0, 3.0]
    target = [0.5, 2.5, 2.0]
    weight = [0.1, 0.2, 0.3]
    lr = 0.05
    for epoch in range(1, 4):
        loss, weight = train_step(data, target, weight, lr)
        print(f"Epoch {epoch}: loss={loss:.4f}, weight={weight}")
