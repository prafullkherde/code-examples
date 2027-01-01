import unittest
from src.example import analyze_rollout

class TestAnalyzeRollout(unittest.TestCase):
    def test_healthy_rollout(self):
        status = {
            "desired": 2,
            "ready": 2,
            "updated": 2,
            "conditions": [{"type": "Available", "status": "True"}]
        }
        result = analyze_rollout(status)
        self.assertTrue(result["healthy"])
        self.assertEqual(result["issues"], [])

    def test_missing_replica(self):
        status = {
            "desired": 3,
            "ready": 1,
            "updated": 3,
            "conditions": [{"type": "Available", "status": "True"}]
        }
        result = analyze_rollout(status)
        self.assertFalse(result["healthy"])
        self.assertIn("Not all replicas are ready", result["issues"]) 

    def test_bad_condition(self):
        status = {
            "desired": 1,
            "ready": 1,
            "updated": 1,
            "conditions": [{"type": "Progressing", "status": "False"}]
        }
        result = analyze_rollout(status)
        self.assertFalse(result["healthy"])
        self.assertIn("Condition Progressing is not True", result["issues"]) 

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            analyze_rollout({"ready": 1})
        with self.assertRaises(TypeError):
            analyze_rollout({"desired":1,"ready":1,"updated":1,"conditions":"bad"})

if __name__ == "__main__":
    unittest.main()
