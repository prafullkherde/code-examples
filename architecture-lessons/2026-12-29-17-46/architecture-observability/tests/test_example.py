import unittest
from src.example import correlate_events

class TestCorrelateEvents(unittest.TestCase):
    def test_valid_trace(self):
        events = [
            {"trace_id": "t1", "step": 1},
            {"trace_id": "t1", "step": 2},
            {"trace_id": "t1", "step": 3},
        ]
        result = correlate_events(events)
        self.assertTrue(result["t1"]["valid"])
        self.assertEqual(result["t1"]["steps"], [1,2,3])

    def test_invalid_trace_missing_step(self):
        events = [
            {"trace_id": "t2", "step": 1},
            {"trace_id": "t2", "step": 3},
        ]
        result = correlate_events(events)
        self.assertFalse(result["t2"]["valid"])
        self.assertEqual(result["t2"]["steps"], [1,3])

    def test_mixed_traces(self):
        events = [
            {"trace_id": "a", "step": 1},
            {"trace_id": "b", "step": 1},
            {"trace_id": "a", "step": 2},
            {"trace_id": "b", "step": 2},
            {"trace_id": "b", "step": 4},
        ]
        res = correlate_events(events)
        self.assertTrue(res["a"]["valid"])
        self.assertFalse(res["b"]["valid"])

    def test_invalid_event_structure(self):
        events = [{"trace_id": 123, "step": "one"}]
        with self.assertRaises(ValueError):
            correlate_events(events)

if __name__ == "__main__":
    unittest.main()
