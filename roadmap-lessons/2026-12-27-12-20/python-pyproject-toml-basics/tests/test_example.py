import unittest
from src.example import load_project_metadata

class TestProjectMetadata(unittest.TestCase):
    def test_load_metadata(self):
        name, version = load_project_metadata()
        self.assertEqual(name, "example-project")
        self.assertEqual(version, "0.1.0")

if __name__ == "__main__":
    unittest.main()
