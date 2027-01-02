class Calculator:
    """A tiny arithmetic helper used for demonstration purposes.

    It holds no internal state; methods are pure functions. The class exists
    so that the test fixture can instantiate an object for each test.
    """

    def add(self, a: int, b: int) -> int:
        """Return the sum of *a* and *b*."""
        return a + b

    def subtract(self, a: int, b: int) -> int:
        """Return *a* minus *b*."""
        return a - b


def main() -> None:
    """Simple entry point used by the README example.

    It creates a Calculator instance to show that the module runs without
    error and prints a friendly message.
    """
    _ = Calculator()
    print("Calculator ready.")


if __name__ == "__main__":
    main()
