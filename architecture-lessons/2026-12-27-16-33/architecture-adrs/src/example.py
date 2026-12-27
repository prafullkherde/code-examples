import json
from typing import List, Dict, Any

REQUIRED_KEYS = ("context", "options", "decision", "consequences", "evidence")

def validate_adr(record: Dict[str, Any]) -> List[str]:
    """Return a list of missing required sections in an ADR.

    An empty list means the record is valid.
    """
    issues: List[str] = []
    for key in REQUIRED_KEYS:
        if key not in record:
            issues.append(f"Missing required section: {key}")
    return issues

if __name__ == "__main__":
    # Demo with fixture data
    good = {
        "context": "We need a logging strategy.",
        "options": ["syslog", "cloud"],
        "decision": "Use syslog.",
        "consequences": "Simple local deployment.",
        "evidence": "Benchmarks show low latency."
    }
    bad = {"context": "Missing everything else."}
    print("Good ADR issues:", json.dumps(validate_adr(good)))
    print("Bad ADR issues:", json.dumps(validate_adr(bad)))
