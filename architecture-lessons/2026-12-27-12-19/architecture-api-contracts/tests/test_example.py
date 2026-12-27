import unittest
from src.example import validate_contract, is_compatible

class TestContractValidator(unittest.TestCase):
    def test_validate_valid(self):
        contract = {"a": 1, "b": "text", "c": {"nested": True}}
        self.assertTrue(validate_contract(contract))

    def test_validate_invalid_key(self):
        contract = {1: "numeric key"}
        self.assertFalse(validate_contract(contract))

    def test_validate_invalid_type(self):
        contract = {"list": [1, 2, 3]}
        self.assertFalse(validate_contract(contract))

    def test_compatible_addition(self):
        old = {"id": 1, "name": "A"}
        new = {"id": 2, "name": "A", "extra": "optional"}
        self.assertTrue(is_compatible(old, new))

    def test_incompatible_missing(self):
        old = {"id": 1, "name": "A"}
        new = {"id": 2}
        self.assertFalse(is_compatible(old, new))

    def test_incompatible_type_change(self):
        old = {"id": 1}
        new = {"id": "one"}
        self.assertFalse(is_compatible(old, new))

if __name__ == '__main__':
    unittest.main()
