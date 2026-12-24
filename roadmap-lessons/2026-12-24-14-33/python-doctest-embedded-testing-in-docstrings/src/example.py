"""Utility functions with doctest examples.

The `factorial` function computes n! for non‑negative integers.

Examples:
>>> factorial(0)
1
>>> factorial(1)
1
>>> factorial(5)
120
>>> factorial(7)
5040
"""

def factorial(n: int) -> int:
    """Return the factorial of a non‑negative integer `n`.

    The implementation uses an iterative loop.
    """
    if n < 0:
        raise ValueError("n must be non‑negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    import doctest
    doctest.testmod()
