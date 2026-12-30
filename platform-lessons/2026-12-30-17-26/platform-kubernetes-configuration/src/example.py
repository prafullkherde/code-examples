import json
from typing import Dict, Set, Tuple

def mask_secrets(config: Dict[str, str]) -> Dict[str, str]:
    """Return a copy of *config* where any key containing the word 'secret'
    (case‑insensitive) has its value replaced by '***'."""
    masked = {}
    for k, v in config.items():
        if 'secret' in k.lower():
            masked[k] = '***'
        else:
            masked[k] = v
    return masked

def check_health(config: Dict[str, str], required: Set[str]) -> bool:
    """Return ``True`` if every key in *required* exists in *config* and is
    non‑empty after masking. Empty strings, ``None`` or missing keys make the
    health check fail.
    """
    for key in required:
        if not config.get(key):
            return False
    return True

def process_config(config: Dict[str, str], required: Set[str]) -> Tuple[Dict[str, str], bool]:
    """Mask secrets and run a health probe.

    Returns a tuple ``(masked_config, is_healthy)``.
    """
    masked = mask_secrets(config)
    healthy = check_health(masked, required)
    return masked, healthy

if __name__ == '__main__':
    sample = {
        'database_url': 'postgres://db',
        'api_key': 'abcd',
        'db_secret': 'supersecret',
        'service_name': 'example',
    }
    required_keys = {'database_url', 'service_name'}
    masked_cfg, ok = process_config(sample, required_keys)
    print('Masked config:', json.dumps(masked_cfg, indent=2))
    print('Health status:', 'OK' if ok else 'FAIL')
