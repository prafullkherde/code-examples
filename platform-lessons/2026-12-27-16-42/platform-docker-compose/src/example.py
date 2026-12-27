import json

def is_service_isolated(compose: dict, service: str, network: str) -> bool:
    """Return True if *service* exists and its ``networks`` list contains exactly *network*.

    Args:
        compose: A dict representing a Docker Compose file (already loaded).
        service: Name of the service to inspect.
        network: Name of the network that should be the sole attachment.
    """
    services = compose.get("services", {})
    svc = services.get(service)
    if not isinstance(svc, dict):
        return False
    nets = svc.get("networks")
    if isinstance(nets, list):
        return nets == [network]
    # ``networks`` can also be a dict with keys as network names
    if isinstance(nets, dict):
        return list(nets.keys()) == [network]
    return False

if __name__ == "__main__":
    demo = {
        "services": {
            "app": {"networks": ["backend"]},
            "db": {"networks": {"backend": None, "monitor": None}},
        },
        "networks": {"backend": {}, "monitor": {}}
    }
    print("app isolated to backend:", is_service_isolated(demo, "app", "backend"))
    print("db isolated to backend:", is_service_isolated(demo, "db", "backend"))
