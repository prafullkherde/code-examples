import unittest
from src.example import capacity_report

class TestCapacityReport(unittest.TestCase):
    def setUp(self):
        self.fixture = {
            "svcA": 300,
            "svcB": 600,
            "svcC": 400,
        }

    def test_load_below_bottleneck(self):
        throughput, report = capacity_report(self.fixture, 200)
        self.assertEqual(throughput, 200)
        self.assertIn("Bottleneck", report)

    def test_load_exceeds_bottleneck(self):
        throughput, report = capacity_report(self.fixture, 500)
        # bottleneck is svcA with 300 rps
        self.assertEqual(throughput, 300)
        self.assertIn("svcA", report)
        self.assertIn("300 rps", report)

    def test_exact_bottleneck(self):
        throughput, report = capacity_report(self.fixture, 300)
        self.assertEqual(throughput, 300)
        self.assertIn("svcA", report)

if __name__ == "__main__":
    unittest.main()
