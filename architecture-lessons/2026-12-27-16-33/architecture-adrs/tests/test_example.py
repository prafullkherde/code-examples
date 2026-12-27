import unittest
from src.example import validate_adr

class TestValidateADR(unittest.TestCase):
    def test_valid_record(self):
        record = {
            "context": "...",
            "options": ["a", "b"],
            "decision": "a",
            "consequences": "...",
            "evidence": "..."
        }
        self.assertEqual(validate_adr(record), [])

    def test_missing_fields(self):
        record = {"context": "Only context present"}
        issues = validate_adr(record)
        self.assertIn("Missing required section: options", issues)
        self.assertIn("Missing required section: decision", issues)
        self.assertIn("Missing required section: consequences", issues)
        self.assertIn("Missing required section: evidence", issues)
        self.assertEqual(len(issues), 4)

if __name__ == "__main__":
    unittest.main()
