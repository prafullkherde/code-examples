import io
import unittest
from src.example import parse_log, format_report

class TestLogParser(unittest.TestCase):
    def test_happy_path(self):
        data = """blog.golang.org 30\n\ngolang.org 10\nlearngoprogramming.com 20\n"""
        stream = io.StringIO(data)
        visits = parse_log(stream)
        expected = {
            "blog.golang.org": 30,
            "golang.org": 10,
            "learngoprogramming.com": 20,
        }
        self.assertEqual(visits, expected)
        report = format_report(visits)
        self.assertIn("TOTAL".ljust(35) + "60", report)

    def test_error_handling_invalid_number(self):
        data = "golang.org -5\n"
        stream = io.StringIO(data)
        with self.assertRaises(ValueError) as cm:
            parse_log(stream)
        self.assertIn('wrong input: "-5" (line #1)', str(cm.exception))

if __name__ == "__main__":
    unittest.main()
