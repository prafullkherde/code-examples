import unittest
from src.example import make_tag

class TestMakeTag(unittest.TestCase):
    def test_valid_tags(self):
        self.assertEqual(make_tag("app", "1.0"), "app:1.0")
        self.assertEqual(make_tag("my-app_2", "10.2"), "my-app_2:10.2")

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            make_tag("invalid name!", "1.0")
        with self.assertRaises(ValueError):
            make_tag("", "1.0")

    def test_invalid_version(self):
        with self.assertRaises(ValueError):
            make_tag("app", "v1")
        with self.assertRaises(ValueError):
            make_tag("app", "1")
        with self.assertRaises(ValueError):
            make_tag("app", "1.0.0")

if __name__ == "__main__":
    unittest.main()
