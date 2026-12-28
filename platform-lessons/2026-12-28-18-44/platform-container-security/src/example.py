import json
from typing import Dict, Iterable, Any

def mask_secrets(config: Dict[str, Any], secret_keys: Iterable[str]) -> Dict[str, Any]:
    """Return a copy of *config* where values for *secret_keys* are replaced with "***".

    Parameters
    ----------
    config: dict
        Flat mapping of configuration names to values.
    secret_keys: iterable of str
        Keys whose values should be masked.

    Returns
    -------
    dict
        New dictionary with secret values masked.

    Raises
    ------
    TypeError
        If *config* is not a dict or *secret_keys* is not iterable of strings.
    """
    if not isinstance(config, dict):
        raise TypeError("config must be a dict")
    if not all(isinstance(k, str) for k in secret_keys):
        raise TypeError("secret_keys must be an iterable of strings")
    secret_set = set(secret_keys)
    return {k: ("***" if k in secret_set else v) for k, v in config.items()}

if __name__ == "__main__":
    sample = {"USER": "alice", "TOKEN": "s3cr3t", "PORT": 8080}
    masked = mask_secrets(sample, ["TOKEN"])
    print(json.dumps(masked, indent=2))
