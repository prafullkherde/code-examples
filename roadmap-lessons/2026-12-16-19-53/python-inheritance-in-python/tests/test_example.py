import unittest
from src.example import Animal, Dog, Cat


class TestInheritance(unittest.TestCase):
    def test_animal_properties(self):
        a = Animal("Generic")
        self.assertEqual(a.name, "Generic")
        self.assertEqual(a.speak(), "...")

    def test_dog_speak(self):
        d = Dog("Buddy")
        self.assertEqual(d.name, "Buddy")
        self.assertEqual(d.speak(), "Woof!")

    def test_cat_speak(self):
        c = Cat("Whiskers")
        self.assertEqual(c.name, "Whiskers")
        self.assertEqual(c.speak(), "Meow!")


if __name__ == "__main__":
    unittest.main()
