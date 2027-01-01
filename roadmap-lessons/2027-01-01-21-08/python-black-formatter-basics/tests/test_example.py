import unittest
from src.example import format_code

class TestFormatCode(unittest.TestCase):
    def test_basic_formatting(self):
        input_code = """
        def greet(name: str) -> str:
\treturn f'Hello, {name}!'
        """
        expected_output = "def greet(name: str) -> str:\n    return f\"Hello, {name}!\"\n"
        self.assertEqual(format_code(input_code), expected_output)

if __name__ == "__main__":
    unittest.main()
