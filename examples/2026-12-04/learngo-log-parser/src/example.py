import sys
from collections import defaultdict
from typing import Dict, Iterable, Tuple


def parse_line(line: str, lineno: int) -> Tuple[str, int]:
    """Parse a single line of the log.

    Expected format: `<domain> <visits>` where ``visits`` is a non‑negative integer.
    Raises ``ValueError`` with a helpful message if the line is malformed.
    """
    parts = line.split()
    if len(parts) != 2:
        raise ValueError(f"wrong input: [{line}] (line #{lineno})")
    domain, visits_str = parts
    try:
        visits = int(visits_str)
    except Exception:
        raise ValueError(f"wrong input: \"{visits_str}\" (line #{lineno})")
    if visits < 0:
        raise ValueError(f"wrong input: \"{visits}\" (line #{lineno})")
    return domain, visits


def parse_log(stream: Iterable[str]) -> Dict[str, int]:
    """Read *stream* line by line and aggregate visits per domain.

    On the first malformed line a ``ValueError`` is raised.
    """
    visits_by_domain: Dict[str, int] = defaultdict(int)
    for lineno, raw in enumerate(stream, start=1):
        line = raw.strip()
        if not line:
            continue  # skip empty lines
        domain, visits = parse_line(line, lineno)
        visits_by_domain[domain] += visits
    return visits_by_domain


def format_report(data: Dict[str, int]) -> str:
    """Return a formatted table for *data*.

    Columns are aligned based on the longest domain name.
    """
    if not data:
        return ""  # nothing to report
    domain_width = max(len(domain) for domain in data.keys())
    header = f"{'DOMAIN'.ljust(domain_width)}   VISITS"
    separator = "-" * (domain_width + 7)
    lines = [header, separator]
    total = 0
    for domain, visits in sorted(data.items()):
        lines.append(f"{domain.ljust(domain_width)}   {visits}")
        total += visits
    lines.append(f"TOTAL{' ' * (domain_width - 5)}   {total}")
    return "\n".join(lines)


def main() -> None:
    try:
        aggregated = parse_log(sys.stdin)
    except ValueError as err:
        print(err)
        sys.exit(1)
    report = format_report(aggregated)
    if report:
        print(report)


if __name__ == "__main__":
    main()
