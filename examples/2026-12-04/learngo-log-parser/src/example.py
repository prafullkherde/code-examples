import sys
from typing import Dict, TextIO


def parse_log(stream: TextIO) -> Dict[str, int]:
    """Parse lines of the form ``<domain> <visits>``.

    Returns a dictionary mapping domain to total visits.
    Raises ``ValueError`` with a descriptive message if a line is malformed.
    """
    visits: Dict[str, int] = {}
    for line_number, raw in enumerate(stream, start=1):
        line = raw.strip()
        if not line:
            # ignore empty lines
            continue
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f"wrong input: [{line}] (line #{line_number})")
        domain, count_str = parts
        if not count_str.lstrip("-").isdigit():
            raise ValueError(f"wrong input: \"{count_str}\" (line #{line_number})")
        count = int(count_str)
        if count < 0:
            raise ValueError(f"wrong input: \"{count_str}\" (line #{line_number})")
        visits[domain] = visits.get(domain, 0) + count
    return visits


def format_report(visits: Dict[str, int]) -> str:
    """Create a pretty‑printed report from the ``visits`` map.

    The output mimics the style shown in the original Go exercise.
    """
    header = "DOMAIN".ljust(35) + "VISITS"
    separator = "-" * 45
    lines = [header, separator]
    total = 0
    for domain in sorted(visits):
        count = visits[domain]
        total += count
        lines.append(domain.ljust(35) + str(count))
    lines.append("TOTAL".ljust(35) + str(total))
    return "\n".join(lines)


def main() -> None:
    try:
        visits = parse_log(sys.stdin)
    except ValueError as err:
        print(err)
        sys.exit(1)
    print(format_report(visits))


if __name__ == "__main__":
    main()
