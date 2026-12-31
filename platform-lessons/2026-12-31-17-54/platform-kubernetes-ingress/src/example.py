import json
from typing import List, Dict, Any

def extract_hosts(ingress: Dict[str, Any]) -> List[str]:
    """Return a list of hostnames from a Kubernetes Ingress dict.

    Args:
        ingress: A dict following the Kubernetes Ingress schema.
    Returns:
        A list of host strings. Empty list if none found.
    Raises:
        TypeError: If ``ingress`` is not a dict.
    """
    if not isinstance(ingress, dict):
        raise TypeError("ingress must be a dict")
    hosts: List[str] = []
    # Safely navigate to spec.rules
    rules = ingress.get("spec", {}).get("rules", [])
    if not isinstance(rules, list):
        return hosts
    for rule in rules:
        if isinstance(rule, dict):
            host = rule.get("host")
            if isinstance(host, str):
                hosts.append(host)
    return hosts

if __name__ == "__main__":
    sample = {
        "apiVersion": "networking.k8s.io/v1",
        "kind": "Ingress",
        "spec": {
            "rules": [
                {"host": "example.com", "http": {}},
                {"host": "api.example.com", "http": {}},
                {"http": {}},
            ]
        },
    }
    print(json.dumps(extract_hosts(sample), indent=2))
