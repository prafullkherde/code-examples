"""Simple log parser implemented with functions.

The parser reads lines of the form "<domain> <visits>" and returns a mapping
of domains to the total number of visits as well as the overall total.
Malformed input results in a ``ValueError`` with a helpful message.
"""

from typing import Iterable, Tuple, Dict

def parse_log(lines: Iterable[str]) -> Tuple[Dict[str, int], int]:
    """Parse log lines and aggregate visit counts.

    Args:
        lines: An iterable of strings, each containing a domain and a visit count.

    Returns:
        A tuple ``(visits_per_domain, total_visits)`` where ``visits_per_domain`` is a
        dictionary mapping domain names to the summed visit count, and ``total_visits``
        is the sum of all visits across domains.

    Raises:
        ValueError: If a line does not contain exactly two fields, if the visit count
        cannot be converted to an integer, or if the visit count is negative.
    """
    visits_per_domain: Dict[str, int] = {}
    total_visits = 0
    line_number = 0

    for raw in lines:
        line_number += 1
        line = raw.strip()
        if not line:
            # Skip empty lines silently.
            continue
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f"wrong input: {parts} (line #{line_number})")
        domain, visits_str = parts
        try:
            visits = int(visits_str)
        except Exception:
            raise ValueError(f"wrong input: {visits_str!r} (line #{line_number})")
        if visits < 0:
            raise ValueError(f"wrong input: {visits_str!r} (line #{line_number})")

        visits_per_domain[domain] = visits_per_domain.get(domain, 0) + visits
        total_visits += visits

    return visits_per_domain, total_visits

# When executed as a script, behave like the original Go example.
if __name__ == "__main__":
    import sys
    try:
        result, total = parse_log(sys.stdin)
        for domain in sorted(result):
            print(f"{domain:<30} {result[domain]:>10}")
        print(f"{'TOTAL':<30} {total:>10}")
    except ValueError as e:
        print(e)
