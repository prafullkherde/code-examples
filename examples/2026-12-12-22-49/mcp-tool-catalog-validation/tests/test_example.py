import json
import unittest
from pathlib import Path
from src.example import validate_catalog, load_and_validate

class TestValidateCatalog(unittest.TestCase):
    def setUp(self):
        # A minimal but valid catalog used as a base for many tests.
        self.base_catalog = {
            "registry_entry": "agents/example",
            "auth_protocol": "OAuth 2.0",
            "error_taxonomy": ["validation_error", "permission_denied", "rate_limited", "upstream_timeout"],
            "max_tools_exposed": 5,
            "tools": [
                {
                    "name": "create_resource",
                    "oauth_scope": "https://www.googleapis.com/auth/cloud-platform",
                    "read_only": False,
                    "requires_human_approval": True,
                    "input_schema": {
                        "additionalProperties": False,
                        "required": ["resource_name", "idempotency_key"],
                        "properties": {
                            "resource_name": {"type": "string"},
                            "idempotency_key": {"type": "string"},
                        },
                    },
                }
            ],
        }

    def test_valid_catalog(self):
        report = validate_catalog(self.base_catalog)
        self.assertEqual(report["status"], "ready")
        self.assertEqual(report["findings"], [])
        self.assertEqual(report["score"], 100)
        self.assertEqual(report["tool_count"], 1)

    def test_missing_error_codes(self):
        catalog = self.base_catalog.copy()
        catalog["error_taxonomy"] = ["validation_error"]  # incomplete set
        report = validate_catalog(catalog)
        self.assertIn("error_taxonomy missing required structured error codes", report["findings"])
        self.assertEqual(report["status"], "blocked")
        # One finding => 85 points
        self.assertEqual(report["score"], 85)

    def test_tool_without_idempotency(self):
        catalog = json.loads(json.dumps(self.base_catalog))  # deep copy
        # Remove idempotency_key from required list
        catalog["tools"][0]["input_schema"]["required"].remove("idempotency_key")
        report = validate_catalog(catalog)
        self.assertIn("mutating tool create_resource must require idempotency_key", report["findings"])
        self.assertEqual(report["status"], "blocked")
        self.assertEqual(report["score"], 85)

    def test_load_and_validate_with_mock_file(self):
        # Write a temporary JSON file and ensure load_and_validate reads it.
        temp_path = Path("outputs") / "temp_catalog.json"
        temp_path.parent.mkdir(exist_ok=True)
        temp_path.write_text(json.dumps(self.base_catalog), encoding="utf-8")
        try:
            report = load_and_validate(temp_path)
            self.assertEqual(report["status"], "ready")
        finally:
            temp_path.unlink()

if __name__ == "__main__":
    unittest.main()
