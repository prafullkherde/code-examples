import unittest
from src.example import parse_log

class TestParseLog(unittest.TestCase):
    def test_normal_input(self):
        lines = [
            "example.com 10",
            "example.org 5",
            "example.com 3",
        ]
        visits, total = parse_log(lines)
        expected_visits = {"example.com": 13, "example.org": 5}
        self.assertEqual(visits, expected_visits)
        self.assertEqual(total, 18)

    def test_malformed_line_wrong_fields(self):
        lines = ["badline"]
        with self.assertRaises(ValueError) as cm:
            parse_log(lines)
        self.assertIn("wrong input", str(cm.exception))

    def test_malformed_line_negative(self):
        lines = ["example.com -1"]
        with self.assertRaises(ValueError) as cm:
            parse_log(lines)
        self.assertIn("wrong input", str(cm.exception))

    def test_malformed_line_non_integer(self):
        lines = ["example.com abc"]
        with self.assertRaises(ValueError) as cm:
            parse_log(lines)
        self.assertIn("wrong input", str(cm.exception))

if __name__ == "__main__":
    unittest.main()
