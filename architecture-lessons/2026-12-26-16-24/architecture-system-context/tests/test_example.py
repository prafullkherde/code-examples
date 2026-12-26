import unittest
from src.example import summarize_context

class TestSummarizeContext(unittest.TestCase):
    def setUp(self):
        self.fixture = {
            "system": "InvoiceService",
            "actors": ["Customer", "AccountingSystem"],
            "containers": {
                "WebApp": "FrontendTeam",
                "Database": "DataTeam",
            },
            "relationships": [
                ("Customer", "WebApp", "uses UI"),
                ("WebApp", "Database", "stores invoices"),
                ("WebApp", "AccountingSystem", "sends invoice data"),
            ],
        }
        self.expected_lines = [
            "System: InvoiceService",
            "Actors: Customer, AccountingSystem",
            "Containers:",
            "  - Database (owner: DataTeam)",
            "  - WebApp (owner: FrontendTeam)",
            "Relationships:",
            "  - Customer -> WebApp: uses UI",
            "  - WebApp -> AccountingSystem: sends invoice data",
            "  - WebApp -> Database: stores invoices",
        ]

    def test_summary_structure(self):
        result = summarize_context(self.fixture)
        self.assertEqual(result.split('\n'), self.expected_lines)

    def test_missing_key_raises(self):
        broken = self.fixture.copy()
        broken.pop('system')
        with self.assertRaises(ValueError):
            summarize_context(broken)

if __name__ == '__main__':
    unittest.main()
