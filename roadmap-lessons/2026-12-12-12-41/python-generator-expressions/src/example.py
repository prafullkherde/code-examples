def sum_of_squares(limit: int) -> int:
    """Return the sum of squares from 0 up to (but not including) *limit* using a generator expression."""
    return sum(x * x for x in range(limit))


def long_words(words):
    """Return a list of words longer than three characters, computed lazily via a generator expression."""
    return list(word for word in words if len(word) > 3)


def first_three_from_generator(gen):
    """Consume the first three items from any iterable/generator and return them as a tuple."""
    result = []
    for _, value in zip(range(3), gen):
        result.append(value)
    return tuple(result)


if __name__ == "__main__":
    # 1. Sum of squares example
    total = sum_of_squares(10)
    print(f"Sum of squares (0-9): {total}")

    # 2. Filtering example
    sample_words = ["hi", "hello", "to", "generator", "expressions", "py"]
    filtered = long_words(sample_words)
    print(f"Long words: {filtered}")

    # 3. Direct iteration over a generator expression
    gen = (i for i in range(10))
    first_three = first_three_from_generator(gen)
    print("First three numbers from generator:", *first_three)
