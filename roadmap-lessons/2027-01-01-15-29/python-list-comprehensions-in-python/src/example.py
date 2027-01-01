"""example.py – Demonstrates a simple list comprehension.

The function ``square_even_numbers`` receives an iterable of integers and returns a
new list containing the squares of the even numbers only.  The implementation
uses a single list comprehension, which replaces the more verbose ``for`` loop
pattern.
"""

def square_even_numbers(nums):
    """Return a list of squares of the even numbers in *nums*.

    Parameters
    ----------
    nums : iterable of int
        The source numbers.

    Returns
    -------
    list[int]
        Squares of the numbers that are divisible by 2.
    """
    # List comprehension: evaluate ``n * n`` for each ``n`` that is even.
    return [n * n for n in nums if n % 2 == 0]


def _demo():
    sample = [1, 2, 3, 4, 5, 6]
    print(f"Original list: {sample}")
    result = square_even_numbers(sample)
    print(f"Even numbers squared: {result}")


if __name__ == "__main__":
    _demo()
