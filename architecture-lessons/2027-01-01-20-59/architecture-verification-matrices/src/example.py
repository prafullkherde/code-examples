# src/example.py
"""Simple verification matrix evaluator.

The public function `evaluate_matrix` receives:
- `matrix`: a list of dicts, each with keys `requirement` and `status`.
- `required`: an iterable of all requirement identifiers that must be covered.

It returns a dict with two lists:
- `uncovered`: requirements from `required` that never appear in the matrix.
- `failed`: requirements whose row status is not "pass".
"""
from __future__ import annotations
from typing import List, Dict, Iterable

def evaluate_matrix(matrix: List[Dict[str, str]], required: Iterable[str]) -> Dict[str, List[str]]:
    """Return uncovered requirements and failed checks.

    Args:
        matrix: List of rows, each row like {"requirement": "REQ-1", "status": "pass"}.
        required: All requirement identifiers that should be covered.
    """
    covered: set[str] = set()
    failed: List[str] = []
    for row in matrix:
        req = row.get("requirement")
        if not req:
            continue
        covered.add(req)
        if row.get("status") != "pass":
            failed.append(req)
    required_set = set(required)
    uncovered = sorted(list(required_set - covered))
    return {"uncovered": uncovered, "failed": sorted(failed)}

if __name__ == "__main__":
    sample_matrix = [
        {"requirement": "REQ-1", "status": "pass"},
        {"requirement": "REQ-2", "status": "fail"},
        {"requirement": "REQ-3", "status": "pass"},
    ]
    all_reqs = ["REQ-1", "REQ-2", "REQ-3", "REQ-4"]
    result = evaluate_matrix(sample_matrix, all_reqs)
    print("Uncovered:", result["uncovered"])
    print("Failed:", result["failed"])
