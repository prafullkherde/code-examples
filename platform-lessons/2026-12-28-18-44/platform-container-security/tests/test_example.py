import unittest
from src.example import mask_secrets

class TestMaskSecrets(unittest.TestCase):
    def test_masks_specified_keys(self):
        cfg = {"api_key": "abc123", "debug": True}
        result = mask_secrets(cfg, ["api_key"])
        self.assertEqual(result["api_key"], "***")
        self.assertTrue(result["debug"])

    def test_leaves_other_keys_intact(self):
        cfg = {"host": "localhost", "port": 5000}
        result = mask_secrets(cfg, ["password"])
        self.assertEqual(result, cfg)

    def test_invalid_config_type(self):
        with self.assertRaises(TypeError):
            mask_secrets([1, 2, 3], ["key"])

    def test_invalid_secret_keys_type(self):
        with self.assertRaises(TypeError):
            mask_secrets({"a": 1}, [1, 2])

if __name__ == "__main__":
    unittest.main()
