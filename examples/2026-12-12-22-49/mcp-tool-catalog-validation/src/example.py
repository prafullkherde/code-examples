"""Simple MCP tool catalog validator used for teaching.

The implementation mirrors the upstream logic but is intentionally
compact and self‑contained.  It only depends on the standard library.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Set

# Path to a default catalog used when the module is executed directly.
DEFAULT_ARTIFACT = Path(__file__).resolve().parents[1] / "outputs" / "mcp-tool-catalog.json"

# The four error codes that every catalog must expose.
_REQUIRED_ERRORS: Set[str] = {
    "validation_error",
    "permission_denied",
    "rate_limited",
    "upstream_timeout",
}

def _add_finding(findings: List[str], condition: bool, message: str) -> None:
    """Append *message* to *findings* if *condition* is True.

    A tiny helper to keep the main validation function readable.
    """
    if condition:
        findings.append(message)


def validate_catalog(catalog: Dict[str, Any]) -> Dict[str, Any]:
    """Validate *catalog* and return a report.

    The report contains:
    * ``status`` – ``"ready"`` when no findings, otherwise ``"blocked"``.
    * ``score`` – 100 minus 15 × number of findings (minimum 0).
    * ``tool_count`` – number of tools declared.
    * ``findings`` – list of human‑readable issue strings.
    """
    findings: List[str] = []

    # Top‑level mandatory fields
    _add_finding(findings, not catalog.get("registry_entry"), "catalog missing Agent Registry entry")
    _add_finding(
        findings,
        catalog.get("auth_protocol") != "OAuth 2.0",
        "auth_protocol must be OAuth 2.0",
    )

    # Error taxonomy validation
    errors = set(catalog.get("error_taxonomy", []))
    _add_finding(
        findings,
        not _REQUIRED_ERRORS.issubset(errors),
        "error_taxonomy missing required structured error codes",
    )

    # Tool list and bounding checks
    tools = catalog.get("tools", [])
    max_tools = catalog.get("max_tools_exposed", 0)
    _add_finding(findings, not tools, "catalog must declare at least one tool")
    _add_finding(
        findings,
        len(tools) > max_tools or max_tools > 20,
        "exposed tool count must stay bounded (<= max_tools_exposed <= 20)",
    )

    for tool in tools:
        tname = tool.get("name", "<unknown>")
        _add_finding(findings, not tool.get("oauth_scope"), f"tool {tname} missing least-privilege oauth_scope")

        schema = tool.get("input_schema", {})
        _add_finding(
            findings,
            schema.get("additionalProperties") is not False,
            f"tool {tname} input_schema must set additionalProperties=false",
        )
        required = set(schema.get("required", []))
        _add_finding(
            findings,
            not required,
            f"tool {tname} input_schema must declare required fields",
        )
        props = schema.get("properties", {})
        if not isinstance(props, dict) or not required.issubset(props.keys()):
            missing = sorted(required - set(props.keys() if isinstance(props, dict) else []))
            _add_finding(
                findings,
                True,
                f"tool {tname} required fields missing from properties: {', '.join(missing)}",
            )

        # Mutating‑tool specific checks
        if not tool.get("read_only", False):
            _add_finding(
                findings,
                "idempotency_key" not in required,
                f"mutating tool {tname} must require idempotency_key",
            )
            _add_finding(
                findings,
                not tool.get("requires_human_approval", False),
                f"mutating tool {tname} should declare requires_human_approval=true",
            )

    score = max(0, 100 - 15 * len(findings))
    status = "ready" if not findings else "blocked"
    return {
        "status": status,
        "score": score,
        "tool_count": len(tools),
        "findings": findings,
    }


def load_and_validate(path: Path = DEFAULT_ARTIFACT) -> Dict[str, Any]:
    """Read *path* as JSON and run :func:`validate_catalog`.

    The function exists so the module can be executed as a script:
    ``python -m src.example``.
    """
    data = json.loads(path.read_text(encoding="utf-8"))
    return validate_catalog(data)


if __name__ == "__main__":
    print(json.dumps(load_and_validate(), indent=2))
