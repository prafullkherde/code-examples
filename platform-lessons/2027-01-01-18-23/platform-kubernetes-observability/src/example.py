import json
from typing import Dict, List, Any

def analyze_rollout(status: Dict[str, Any]) -> Dict[str, Any]:
    """Assess a simplified Kubernetes rollout status.

    The *status* dict must contain the integer keys ``desired``, ``ready`` and ``updated``
    and a ``conditions`` list where each element is a dict with ``type`` and ``status``.
    Returns a dict with:
        ``healthy`` – ``True`` if ready == desired and all conditions are "True".
        ``issues`` – list of human‑readable problem strings.
    """
    required_keys = {"desired", "ready", "updated", "conditions"}
    missing = required_keys - status.keys()
    if missing:
        raise ValueError(f"Missing keys in rollout status: {missing}")
    if not isinstance(status["conditions"], list):
        raise TypeError("'conditions' must be a list")
    issues: List[str] = []
    if status["ready"] < status["desired"]:
        issues.append("Not all replicas are ready")
    if status["updated"] < status["desired"]:
        issues.append("Not all replicas are updated")
    for cond in status["conditions"]:
        if cond.get("status") != "True":
            issues.append(f"Condition {cond.get('type','?')} is not True")
    healthy = not issues
    return {"healthy": healthy, "issues": issues}

if __name__ == "__main__":
    example = {
        "desired": 3,
        "ready": 2,
        "updated": 2,
        "conditions": [{"type": "Available", "status": "True"}]
    }
    result = analyze_rollout(example)
    print(json.dumps(result, indent=2))
