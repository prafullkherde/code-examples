import json
from typing import Dict, List, Any

def _has_unique_owners(entities: List[Dict[str, Any]]) -> bool:
    owners = {}
    for e in entities:
        name = e.get('name')
        owner = e.get('owner')
        if not name or not owner:
            return False
        if name in owners and owners[name] != owner:
            return False
        owners[name] = owner
    return True

def _relations_reference_valid_contexts(relations: List[Dict[str, Any]], contexts: List[str]) -> bool:
    for r in relations:
        src = r.get('source')
        tgt = r.get('target')
        if src not in contexts or tgt not in contexts:
            return False
    return True

def validate_context_map(map_data: Dict[str, Any]) -> bool:
    """Return True if *map_data* describes a valid bounded‑context map.

    Expected shape:
    {
        "contexts": ["Order", "Customer"],
        "entities": [{"name": "address", "owner": "Customer"}, ...],
        "relations": [{"source": "Order", "target": "Customer"}, ...]
    }
    """
    try:
        contexts = map_data["contexts"]
        entities = map_data["entities"]
        relations = map_data["relations"]
    except (KeyError, TypeError):
        return False
    if not isinstance(contexts, list) or not isinstance(entities, list) or not isinstance(relations, list):
        return False
    if not all(isinstance(c, str) for c in contexts):
        return False
    if not _has_unique_owners(entities):
        return False
    if not _relations_reference_valid_contexts(relations, contexts):
        return False
    return True

if __name__ == "__main__":
    valid_map = {
        "contexts": ["Order", "Customer"],
        "entities": [
            {"name": "order_id", "owner": "Order"},
            {"name": "address", "owner": "Customer"},
        ],
        "relations": [{"source": "Order", "target": "Customer"}],
    }
    invalid_map = {
        "contexts": ["Order"],
        "entities": [
            {"name": "order_id", "owner": "Order"},
            {"name": "address", "owner": "Customer"},  # owner not declared
        ],
        "relations": [{"source": "Order", "target": "Customer"}],  # target missing
    }
    print("Valid" if validate_context_map(valid_map) else "Invalid")
    print("Valid" if validate_context_map(invalid_map) else "Invalid")
