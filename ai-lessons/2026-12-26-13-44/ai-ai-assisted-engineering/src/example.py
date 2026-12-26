# src/example.py
"""Factorial utility module.

Provides a single public function :func:`factorial` that computes the
factorial of a non‑negative integer. Includes a small ``__main__`` demo.
"""

from __future__ import annotations

def factorial(n: int) -> int:
    """Return the factorial of *n*.

    Args:
        n: Non‑negative integer.
    Raises:
        ValueError: If *n* is negative.
    """
    if n < 0:
        raise ValueError("factorial is undefined for negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    demo_val = 5
    print(f"factorial({demo_val}) = {factorial(demo_val)}")
