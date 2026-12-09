def greet(name: str) -> str:
    """Return a greeting message for *name*.

    Demonstrates variable assignment, a simple if‑statement and
    the use of a colon to start a block.
    """
    # Variable assignment
    message = f"Hello, {name}!"

    # Simple conditional block
    if name.lower() == "alice":
        message += "\nAlice is a developer."
    else:
        message += "\nNice to meet you."

    # Loop block to show repeated work
    numbers = []
    for i in range(5):
        numbers.append(str(i))
    message += "\nNumbers: " + " ".join(numbers) + " "
    return message


if __name__ == "__main__":
    # Run the example with a sample name
    print(greet("Alice"))
