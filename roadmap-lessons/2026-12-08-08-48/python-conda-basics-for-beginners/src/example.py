from __future__ import annotations
from typing import List, Dict

def create_environment(name: str, packages: List[str]) -> Dict[str, List[str]]:
    """Return a simple representation of a Conda environment.

    The returned object is a dictionary with a single key – the environment name –
    mapping to the list of package names.
    """
    return {name: packages.copy()}


def list_environment(env: Dict[str, List[str]]) -> List[str]:
    """Extract the package list from the environment dictionary.

    The function assumes the dictionary contains exactly one key.
    """
    if not env:
        return []
    # Get the first (and only) value which is the package list
    _, packages = next(iter(env.items()))
    return packages


def _print_environment(name: str, packages: List[str]) -> None:
    print(f"Creating environment '{name}' with packages: {', '.join(packages)}")
    print(f"Environment '{name}' contains:")
    for pkg in packages:
        print(f" - {pkg}")


if __name__ == "__main__":
    sample_name = "myenv"
    sample_packages = ["numpy", "pandas", "matplotlib"]
    env = create_environment(sample_name, sample_packages)
    _print_environment(sample_name, list_environment(env))
