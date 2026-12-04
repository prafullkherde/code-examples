import unittest
from src.example import extract_domain

class TestExtractDomain(unittest.TestCase):
    def test_regular_url(self):
        url = "https://docs.python.org/3/library/urllib.parse.html"
        result = extract_domain(url)
        expected = {"original": url, "domain": "docs.python.org"}
        self.assertEqual(result, expected)

    def test_url_with_port(self):
        url = "http://example.com:8080/path"
        result = extract_domain(url)
        self.assertEqual(result["domain"], "example.com:8080")

    def test_missing_scheme_raises(self):
        # Without a scheme, urlparse cannot determine a netloc.
        url = "www.example.com/page"
        with self.assertRaises(ValueError):
            extract_domain(url)

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            extract_domain(123)

if __name__ == "__main__":
    unittest.main()
