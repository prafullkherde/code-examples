def is_palindrome(s: str) -> bool:
    """Return True if *s* reads the same forwards and backwards.

    The check is case‑sensitive and does not ignore spaces – this keeps the
    implementation simple for the introductory lesson.
    """
    return s == s[::-1]


if __name__ == "__main__":
    sample = "Racecar"
    print(f"'{sample}' is a palindrome: {is_palindrome(sample)}")
