import re

def make_tag(name: str, version: str) -> str:
    """Return a Docker image tag ``name:version`` after simple validation.

    Args:
        name: Repository name – non‑empty, letters, digits, ``_`` or ``-``.
        version: Version string of the form ``X.Y`` where X and Y are integers.

    Raises:
        ValueError: If either argument does not meet the criteria.
    """
    if not isinstance(name, str) or not isinstance(version, str):
        raise ValueError("name and version must be strings")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError(f"Invalid repository name: {name!r}")
    if not re.fullmatch(r"\d+\.\d+", version):
        raise ValueError(f"Invalid version format: {version!r}")
    return f"{name}:{version}"

if __name__ == "__main__":
    # Demonstration of the public function
    examples = [
        ("my_app", "1.0"),
        ("web-server", "2.3"),
        ("bad name", "1.0"),
        ("good", "v1"),
    ]
    for n, v in examples:
        try:
            tag = make_tag(n, v)
            print(f"✅ {n!r} + {v!r} -> {tag}")
        except ValueError as e:
            print(f"❌ {n!r} + {v!r} -> {e}")
