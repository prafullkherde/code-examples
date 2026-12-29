import json
from typing import List, Dict, Any

def correlate_events(events: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Group events by ``trace_id`` and verify step continuity.

    Returns a mapping:
        trace_id -> {"steps": List[int], "valid": bool}
    """
    traces: Dict[str, List[int]] = {}
    for ev in events:
        tid = ev.get("trace_id")
        step = ev.get("step")
        if not isinstance(tid, str) or not isinstance(step, int):
            raise ValueError("Each event needs 'trace_id' (str) and 'step' (int)")
        traces.setdefault(tid, []).append(step)
    result: Dict[str, Dict[str, Any]] = {}
    for tid, steps in traces.items():
        sorted_steps = sorted(steps)
        expected = list(range(1, len(sorted_steps) + 1))
        result[tid] = {"steps": sorted_steps, "valid": sorted_steps == expected}
    return result

if __name__ == "__main__":
    sample = [
        {"trace_id": "alpha", "step": 1},
        {"trace_id": "alpha", "step": 2},
        {"trace_id": "beta", "step": 1},
        {"trace_id": "beta", "step": 3},
    ]
    summary = correlate_events(sample)
    print(json.dumps(summary, indent=2))
