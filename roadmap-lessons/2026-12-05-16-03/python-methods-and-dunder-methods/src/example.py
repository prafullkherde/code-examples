class Rectangle:
    """Simple rectangle demonstrating regular and dunder methods.

    Attributes:
        width (int|float): Width of the rectangle.
        height (int|float): Height of the rectangle.
    """

    def __init__(self, width, height):
        """Initialize a new Rectangle.

        Args:
            width: The rectangle's width.
            height: The rectangle's height.
        """
        self.width = width
        self.height = height

    def area(self):
        """Return the area of the rectangle (regular method)."""
        return self.width * self.height

    def __str__(self):
        """Human‑readable string representation used by ``print`` and ``str``."""
        return f"Rectangle(width={self.width}, height={self.height})"

    def __repr__(self):
        """Official representation that could be used to recreate the object."""
        return f"Rectangle({self.width!r}, {self.height!r})"

    def __add__(self, other):
        """Define ``+`` for rectangles.

        Adding two rectangles creates a new rectangle whose dimensions are the
        sums of the corresponding dimensions.
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return Rectangle(self.width + other.width, self.height + other.height)

# Simple demo when the file is executed directly
if __name__ == "__main__":
    r1 = Rectangle(3, 4)
    r2 = Rectangle(5, 2)
    print(r1)          # -> Rectangle(width=3, height=4)
    print(r2)          # -> Rectangle(width=5, height=2)
    r3 = r1 + r2
    print(r3)          # -> Rectangle(width=8, height=6)
    print(f"Area of r3: {r3.area()}")
