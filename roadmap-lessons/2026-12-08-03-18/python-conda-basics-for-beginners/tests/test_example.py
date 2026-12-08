import unittest
from src.example import create_environment, list_environment

class TestCondaExample(unittest.TestCase):
    def test_create_environment(self):
        env = create_environment("testenv", ["pkg1", "pkg2"])
        self.assertIn("testenv", env)
        self.assertEqual(env["testenv"], ["pkg1", "pkg2"])

    def test_list_environment(self):
        env = {"myenv": ["a", "b", "c"]}
        packages = list_environment(env)
        self.assertListEqual(packages, ["a", "b", "c"])

if __name__ == "__main__":
    unittest.main()
