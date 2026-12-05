import unittest
from src.example import build_layout

class TestExample(unittest.TestCase):
    def test_build_layout(self):
        expected = (
            "<div>\n"
            "  <h1>My First Dash‑Like App</h1>\n"
            "  <p>Welcome to a simulated Dash layout.</p>\n"
            "</div>"
        )
        self.assertEqual(build_layout(), expected)

if __name__ == "__main__":
    unittest.main()
