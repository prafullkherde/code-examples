import time

def evaluate_failure(policy: dict, attempts: int, elapsed: float) -> bool:
    """Return ``True`` if the operation may continue (retry or fallback).

    ``policy`` keys:
        - ``max_attempts`` (int): maximum allowed attempts.
        - ``timeout_seconds`` (float): maximum cumulative time before giving up.
        - ``fallback_allowed`` (bool): whether a timeout can be handled by a fallback.
    ``attempts`` is the number of attempts already made (including the current one).
    ``elapsed`` is the total time spent so far.
    """
    if attempts > policy.get('max_attempts', 3):
        return False
    if elapsed > policy.get('timeout_seconds', 2.0):
        return policy.get('fallback_allowed', False)
    return True

def main():
    policy = {'max_attempts': 3, 'timeout_seconds': 2.0, 'fallback_allowed': True}
    scenarios = [
        (1, 0.5),   # first try, quick
        (4, 0.5),   # too many attempts
        (2, 3.0),   # timeout but fallback allowed
    ]
    for attempts, elapsed in scenarios:
        allowed = evaluate_failure(policy, attempts, elapsed)
        print(f"Attempts={attempts}, elapsed={elapsed}s → allowed={allowed}")

if __name__ == '__main__':
    main()
