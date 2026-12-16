class Animal:
    """Base class for all animals."""

    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        """Return a generic sound. Subclasses should override this."""
        return "..."


class Dog(Animal):
    """Dog inherits from Animal and overrides speak."""

    def speak(self) -> str:
        return "Woof!"


class Cat(Animal):
    """Cat inherits from Animal and overrides speak."""

    def speak(self) -> str:
        return "Meow!"


def main() -> None:
    buddy = Dog("Buddy")
    whiskers = Cat("Whiskers")
    print(f"{buddy.name} says: {buddy.speak()}")
    print(f"{whiskers.name} says: {whiskers.speak()}")


if __name__ == "__main__":
    main()
