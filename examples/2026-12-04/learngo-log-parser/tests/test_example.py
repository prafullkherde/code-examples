import io
import unittest
from src.example import parse_log, format_report

class TestLogParser(unittest.TestCase):
    def test_valid_input(self):
        data = """blog.golang.org 30\ngolang.org 10\nlearngoprogramming.com 20\n"""
        stream = io.StringIO(data)
        result = parse_log(stream)
        expected = {
            "blog.golang.org": 30,
            "golang.org": 10,
            "learngoprogramming.com": 20,
        }
        self.assertEqual(result, expected)
        report = format_report(result)
        # Check that total line is correct
        self.assertIn("TOTAL", report)
        self.assertIn("60", report)

    def test_missing_field_error(self):
        data = """blog.golang.org 30\ninvalid_line\n"""
        stream = io.StringIO(data)
        with self.assertRaises(ValueError) as ctx:
            parse_log(stream)
        self.assertIn("wrong input", str(ctx.exception))
        self.assertIn("invalid_line", str(ctx.exception))
        self.assertIn("line #2", str(ctx.exception))

    def test_negative_visits_error(self):
        data = """golang.org -5\n"""
        stream = io.StringIO(data)
        with self.assertRaises(ValueError) as ctx:
            parse_log(stream)
        self.assertIn("-5", str(ctx.exception))
        self.assertIn("line #1", str(ctx.exception))

    def test_non_integer_visits_error(self):
        data = """golang.org ten\n"""
        stream = io.StringIO(data)
        with self.assertRaises(ValueError) as ctx:
            parse_log(stream)
        self.assertIn("ten", str(ctx.exception))
        self.assertIn("line #1", str(ctx.exception))

if __name__ == "__main__":
    unittest.main()
