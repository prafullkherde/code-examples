import json
from typing import Any, Dict

def validate_contract(contract: Dict[str, Any]) -> bool:
    """Very small validator: ensure all keys are strings and values are of allowed types.
    Allowed types: str, int, float, bool, None, dict (nested).
    Returns True if contract is structurally valid.
    """
    allowed = (str, int, float, bool, type(None), dict)
    for key, value in contract.items():
        if not isinstance(key, str):
            return False
        if not isinstance(value, allowed):
            return False
        if isinstance(value, dict):
            if not validate_contract(value):
                return False
    return True

def is_compatible(old: Dict[str, Any], new: Dict[str, Any]) -> bool:
    """Check backward compatibility.
    Rules:
    * Removing a field is breaking.
    * Changing a field type is breaking.
    * Adding new optional fields (present in new but not old) is compatible.
    """
    # All old fields must exist in new with same type
    for key, old_val in old.items():
        if key not in new:
            return False
        new_val = new[key]
        if type(old_val) is not type(new_val):
            return False
        if isinstance(old_val, dict):
            if not is_compatible(old_val, new_val):
                return False
    return True

if __name__ == '__main__':
    old_contract = {
        "id": 1,
        "name": "Item",
        "metadata": {"created": "2023-01-01"}
    }
    new_contract = {
        "id": 2,
        "name": "Item",
        "metadata": {"created": "2023-01-01"},
        "description": "optional"
    }
    print("Valid old:", validate_contract(old_contract))
    print("Valid new:", validate_contract(new_contract))
    print("Compatible?", is_compatible(old_contract, new_contract))
