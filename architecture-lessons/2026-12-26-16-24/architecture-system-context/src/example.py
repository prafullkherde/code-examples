# src/example.py
"""Simple deterministic C4 System Context summariser.
The module provides a single public function ``summarize_context`` that
receives a dictionary describing actors, the main system and its containers
and returns a human‑readable multi‑line summary.
The data format is intentionally tiny and uses only standard‑library types.
"""
from __future__ import annotations
from typing import Dict, List, Any

def _format_list(items: List[str]) -> str:
    return ", ".join(items) if items else "(none)"

def summarize_context(spec: Dict[str, Any]) -> str:
    """Return a textual description of the system context.

    ``spec`` expects the following keys:
    - ``system``: name of the primary system (str).
    - ``actors``: list of actor names (list[str]).
    - ``containers``: dict mapping container name to its owner (str).
    - ``relationships``: list of tuples (source, target, description).

    The function validates the structure and raises ``ValueError`` on
    malformed input. The output is deterministic for the same input.
    """
    # basic validation
    required = {"system", "actors", "containers", "relationships"}
    if not required.issubset(spec):
        raise ValueError(f"Missing keys in spec, required: {required}")
    system: str = spec["system"]
    actors: List[str] = spec["actors"]
    containers: Dict[str, str] = spec["containers"]
    relationships: List[tuple] = spec["relationships"]

    lines = [f"System: {system}", f"Actors: {_format_list(actors)}", "Containers:"]
    for name, owner in sorted(containers.items()):
        lines.append(f"  - {name} (owner: {owner})")
    lines.append("Relationships:")
    for src, tgt, desc in sorted(relationships):
        lines.append(f"  - {src} -> {tgt}: {desc}")
    return "\n".join(lines)

if __name__ == "__main__":
    # deterministic fixture data
    fixture = {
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
    print(summarize_context(fixture))
