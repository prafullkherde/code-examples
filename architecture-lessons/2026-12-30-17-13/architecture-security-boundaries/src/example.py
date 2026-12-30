import typing

def is_trusted_flow(source: str, destination: str, trust_map: typing.Dict[str, typing.List[str]]) -> bool:
    """Return True if *destination* is directly reachable from *source* according to *trust_map*.

    *trust_map* maps a zone name to a list of zones it may directly send data to.
    """
    allowed = trust_map.get(source, [])
    return destination in allowed

if __name__ == "__main__":
    # Example trust boundaries
    trust_map = {
        "public": ["dmz"],
        "dmz": ["internal"],
        "internal": []
    }
    print(is_trusted_flow("public", "dmz", trust_map))        # True
    print(is_trusted_flow("public", "internal", trust_map))   # False
