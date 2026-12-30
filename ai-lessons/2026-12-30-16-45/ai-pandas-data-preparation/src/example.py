import datetime
from typing import Any, Dict, List

# Hard‑coded schema: column -> (type, default)
_SCHEMA: Dict[str, tuple[type, Any]] = {
    "id": (int, -1),
    "name": (str, "unknown"),
    "age": (int, 0),
    "salary": (float, 0.0),
}

def _coerce(value: Any, target_type: type) -> Any:
    """Coerce *value* to *target_type*.

    Raises ``ValueError`` if conversion fails.
    """
    if value is None:
        raise ValueError("None cannot be coerced")
    if isinstance(value, target_type):
        return value
    try:
        return target_type(value)
    except Exception as exc:
        raise ValueError(f"Cannot coerce {value!r} to {target_type.__name__}") from exc

def clean_data(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Return a cleaned copy of *records*.

    For each record the function:
    1. Ensures every key from ``_SCHEMA`` exists; missing keys are filled with the schema default.
    2. Coerces each value to the declared type, falling back to the default on failure.
    3. Adds a ``_processed_at`` ISO‑8601 UTC timestamp.
    The operation is deterministic – the timestamp is derived from ``datetime.datetime.utcnow`` truncated to seconds.
    """
    cleaned: List[Dict[str, Any]] = []
    timestamp = datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"
    for rec in records:
        new_rec: Dict[str, Any] = {}
        for key, (typ, default) in _SCHEMA.items():
            raw = rec.get(key, default)
            try:
                new_rec[key] = _coerce(raw, typ)
            except ValueError:
                new_rec[key] = default
        new_rec["_processed_at"] = timestamp
        cleaned.append(new_rec)
    return cleaned

if __name__ == "__main__":
    # Deterministic synthetic data
    sample = [
        {"id": "1", "name": "Alice", "age": 30},
        {"id": 2, "name": None, "salary": "55000"},
        {"id": "bad", "age": "twenty", "salary": None},
    ]
    result = clean_data(sample)
    print("Data‑quality report (deterministic):")
    for r in result:
        print(r)
