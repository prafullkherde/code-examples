import unittest
from src.example import validate_context_map

class TestContextMapValidator(unittest.TestCase):
    def setUp(self):
        self.valid_map = {
            "contexts": ["Order", "Customer"],
            "entities": [
                {"name": "order_id", "owner": "Order"},
                {"name": "address", "owner": "Customer"},
            ],
            "relations": [{"source": "Order", "target": "Customer"}],
        }
        self.invalid_map_missing_owner = {
            "contexts": ["Order", "Customer"],
            "entities": [
                {"name": "order_id", "owner": "Order"},
                {"name": "address", "owner": ""},
            ],
            "relations": [{"source": "Order", "target": "Customer"}],
        }
        self.invalid_map_unknown_context = {
            "contexts": ["Order"],
            "entities": [
                {"name": "order_id", "owner": "Order"},
                {"name": "address", "owner": "Customer"},
            ],
            "relations": [{"source": "Order", "target": "Customer"}],
        }
    def test_valid(self):
        self.assertTrue(validate_context_map(self.valid_map))
    def test_missing_owner(self):
        self.assertFalse(validate_context_map(self.invalid_map_missing_owner))
    def test_unknown_context(self):
        self.assertFalse(validate_context_map(self.invalid_map_unknown_context))

if __name__ == "__main__":
    unittest.main()
