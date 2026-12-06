def square_numbers(numbers):
    """Return a new list with each number squared.

    Args:
        numbers (list[int]): List of integers.

    Returns:
        list[int]: List containing the square of each input integer.
    """
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list of integers")
    result = []
    for n in numbers:
        if not isinstance(n, int):
            raise TypeError("All elements must be integers")
        result.append(n * n)
    return result


def main():
    original = [1, 2, 3, 4, 5]
    squared = square_numbers(original)
    print(f"Original list: {original}")
    print(f"Squared list: {squared}")


if __name__ == "__main__":
    main()
