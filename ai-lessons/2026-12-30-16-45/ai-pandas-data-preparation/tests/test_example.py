import unittest
from src.example import clean_data

class TestCleanData(unittest.TestCase):
    def test_happy_path(self):
        records = [{"id": 1, "name": "Bob", "age": 25, "salary": 50000.0}]
        cleaned = clean_data(records)
        self.assertEqual(cleaned[0]["id"], 1)
        self.assertEqual(cleaned[0]["name"], "Bob")
        self.assertEqual(cleaned[0]["age"], 25)
        self.assertEqual(cleaned[0]["salary"], 50000.0)
        self.assertIn("_processed_at", cleaned[0])

    def test_missing_and_default(self):
        records = [{"id": None}]
        cleaned = clean_data(records)
        # defaults from schema
        self.assertEqual(cleaned[0]["id"], -1)
        self.assertEqual(cleaned[0]["name"], "unknown")
        self.assertEqual(cleaned[0]["age"], 0)
        self.assertEqual(cleaned[0]["salary"], 0.0)

    def test_type_coercion_failure(self):
        records = [{"id": "abc", "age": "notanint", "salary": "12.34"}]
        cleaned = clean_data(records)
        # id and age fall back to defaults, salary coerces successfully
        self.assertEqual(cleaned[0]["id"], -1)
        self.assertEqual(cleaned[0]["age"], 0)
        self.assertAlmostEqual(cleaned[0]["salary"], 12.34)

if __name__ == "__main__":
    unittest.main()
