import unittest
from src.example import process_config

class TestProcessConfig(unittest.TestCase):
    def test_mask_and_health_ok(self):
        cfg = {'user': 'alice', 'db_secret': 'pwd', 'service': 'svc'}
        required = {'user', 'service'}
        masked, healthy = process_config(cfg, required)
        self.assertEqual(masked['db_secret'], '***')
        self.assertTrue(healthy)

    def test_missing_required(self):
        cfg = {'user': 'bob', 'db_secret': 'pwd'}
        required = {'user', 'service'}
        _, healthy = process_config(cfg, required)
        self.assertFalse(healthy)

    def test_empty_required_value(self):
        cfg = {'user': '', 'service': 'svc'}
        required = {'user', 'service'}
        _, healthy = process_config(cfg, required)
        self.assertFalse(healthy)

if __name__ == '__main__':
    unittest.main()
