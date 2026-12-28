import unittest
from src.example import evaluate_failure

class TestFailurePolicy(unittest.TestCase):
    def setUp(self):
        self.policy = {'max_attempts': 3, 'timeout_seconds': 2.0, 'fallback_allowed': True}

    def test_under_limits(self):
        self.assertTrue(evaluate_failure(self.policy, 1, 0.5))

    def test_exceed_attempts(self):
        self.assertFalse(evaluate_failure(self.policy, 5, 0.1))

    def test_timeout_with_fallback(self):
        self.assertTrue(evaluate_failure(self.policy, 2, 3.0))

    def test_timeout_without_fallback(self):
        policy_no_fallback = self.policy.copy()
        policy_no_fallback['fallback_allowed'] = False
        self.assertFalse(evaluate_failure(policy_no_fallback, 2, 3.0))

if __name__ == '__main__':
    unittest.main()
