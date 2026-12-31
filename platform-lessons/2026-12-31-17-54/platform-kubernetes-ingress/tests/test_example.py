import unittest
from src.example import extract_hosts

class TestExtractHosts(unittest.TestCase):
    def test_valid_ingress(self):
        ingress = {
            "spec": {
                "rules": [
                    {"host": "example.com"},
                    {"host": "api.example.com"},
                    {"http": {}},
                ]
            }
        }
        self.assertEqual(extract_hosts(ingress), ["example.com", "api.example.com"])

    def test_no_rules(self):
        ingress = {"spec": {}}
        self.assertEqual(extract_hosts(ingress), [])

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            extract_hosts(["not", "a", "dict"])

    def test_malformed_rules(self):
        ingress = {"spec": {"rules": "not-a-list"}}
        self.assertEqual(extract_hosts(ingress), [])

if __name__ == "__main__":
    unittest.main()
