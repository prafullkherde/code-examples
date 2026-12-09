import unittest
from src.example import Rectangle

class TestRectangle(unittest.TestCase):
    def setUp(self):
        self.r1 = Rectangle(3, 4)
        self.r2 = Rectangle(5, 2)

    def test_area(self):
        self.assertEqual(self.r1.area(), 12)
        self.assertEqual(self.r2.area(), 10)

    def test_str(self):
        self.assertEqual(str(self.r1), "Rectangle(width=3, height=4)")
        self.assertEqual(str(self.r2), "Rectangle(width=5, height=2)")

    def test_addition(self):
        r3 = self.r1 + self.r2
        self.assertIsInstance(r3, Rectangle)
        self.assertEqual(r3.width, 8)
        self.assertEqual(r3.height, 6)
        self.assertEqual(str(r3), "Rectangle(width=8, height=6)")

if __name__ == "__main__":
    unittest.main()
