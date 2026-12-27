import unittest
from src.example import is_service_isolated

class TestIsServiceIsolated(unittest.TestCase):
    def setUp(self):
        self.compose = {
            "services": {
                "web": {"networks": ["frontend"]},
                "api": {"networks": {"frontend": None}},
                "worker": {"networks": ["backend", "frontend"]},
            },
            "networks": {"frontend": {}, "backend": {}}
        }

    def test_isolated_list(self):
        self.assertTrue(is_service_isolated(self.compose, "web", "frontend"))

    def test_isolated_dict(self):
        self.assertTrue(is_service_isolated(self.compose, "api", "frontend"))

    def test_not_isolated_multiple(self):
        self.assertFalse(is_service_isolated(self.compose, "worker", "frontend"))

    def test_missing_service(self):
        self.assertFalse(is_service_isolated(self.compose, "missing", "frontend"))

    def test_wrong_network(self):
        self.assertFalse(is_service_isolated(self.compose, "web", "backend"))

if __name__ == "__main__":
    unittest.main()
