import unittest
from src.example import is_trusted_flow

class TestTrustBoundaries(unittest.TestCase):
    def setUp(self):
        self.trust_map = {
            "public": ["dmz"],
            "dmz": ["internal"],
            "internal": []
        }

    def test_allowed_direct(self):
        self.assertTrue(is_trusted_flow("public", "dmz", self.trust_map))

    def test_disallowed_direct(self):
        self.assertFalse(is_trusted_flow("public", "internal", self.trust_map))

    def test_allowed_second_hop(self):
        # Function only checks direct trust; second hop is not allowed directly.
        self.assertFalse(is_trusted_flow("dmz", "public", self.trust_map))

    def test_unknown_source(self):
        self.assertFalse(is_trusted_flow("unknown", "dmz", self.trust_map))

if __name__ == "__main__":
    unittest.main()
