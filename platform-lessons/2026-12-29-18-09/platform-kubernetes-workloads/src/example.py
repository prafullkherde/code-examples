import json

def summarize_deployment(replica_count: int, image: str) -> dict:
    """Return a minimal representation of a Kubernetes Deployment.

    Args:
        replica_count: Number of pod replicas (must be a non‑negative int).
        image: Container image name (must be a non‑empty string).

    Returns:
        dict with keys 'replicas' and 'image'.

    Raises:
        ValueError: If inputs are of the wrong type or invalid.
    """
    if not isinstance(replica_count, int):
        raise ValueError("replica_count must be an integer")
    if replica_count < 0:
        raise ValueError("replica_count cannot be negative")
    if not isinstance(image, str):
        raise ValueError("image must be a string")
    if not image:
        raise ValueError("image cannot be empty")
    return {"replicas": replica_count, "image": image}

if __name__ == "__main__":
    # Demonstration of the public API
    demo = summarize_deployment(3, "nginx:latest")
    print(json.dumps(demo, indent=2))
