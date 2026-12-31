import json
from typing import Dict, List, Tuple

def capacity_report(fixture: Dict[str, int], load: int) -> Tuple[int, str]:
    """Return the achievable throughput and a bottleneck description.

    Args:
        fixture: Mapping of component name to its max capacity (requests per second).
        load: Desired incoming request rate.
    Returns:
        A tuple of (throughput, report). Throughput is the lesser of the load and the
        smallest component capacity. Report explains the limiting component.
    """
    # Find the component with the smallest capacity
    bottleneck = min(fixture.items(), key=lambda item: item[1])
    max_possible = min(load, bottleneck[1])
    report = f"Bottleneck: {bottleneck[0]} (max {bottleneck[1]} rps). "
    report += f"Achievable throughput: {max_possible} rps."
    return max_possible, report

if __name__ == "__main__":
    # Fixture data: component -> capacity (requests per second)
    fixture_data = {
        "frontend": 1200,
        "api": 800,
        "database": 500,
        "cache": 1500,
    }
    desired_load = 1000
    throughput, report = capacity_report(fixture_data, desired_load)
    print(json.dumps({"throughput": throughput, "report": report}, indent=2))
