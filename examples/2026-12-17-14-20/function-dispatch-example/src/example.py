"""Utility module demonstrating a simple dispatch function.

The `apply_operation` function performs basic arithmetic based on a string
specifier. It is deliberately tiny so that learners can focus on:

* defining a function
* handling parameters
* using an `if/elif/else` chain for control flow
* returning a value
* raising an exception for unsupported input
"""

def apply_operation(a: float, b: float, op: str) -> float:
    """Apply a basic arithmetic operation.

    Parameters
    ----------
    a: float
        The first operand.
    b: float
        The second operand.
    op: str
        One of ``"add"``, ``"sub"``, ``"mul"`` or ``"div"``.

    Returns
    -------
    float
        The result of the operation.

    Raises
    ------
    ValueError
        If *op* is not one of the supported operation strings.
    ZeroDivisionError
        Propagated automatically when ``op == "div"`` and ``b == 0``.
    """
    if op == "add":
        return a + b
    elif op == "sub":
        return a - b
    elif op == "mul":
        return a * b
    elif op == "div":
        return a / b  # let ZeroDivisionError surface naturally
    else:
        raise ValueError(f"Unsupported operation: {op!r}")
