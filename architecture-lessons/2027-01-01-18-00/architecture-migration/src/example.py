import typing

Slice = typing.TypedDict('Slice', {
    'id': str,
    'depends_on': typing.List[str],
    'rollback': str,
})

def _check_dependencies(plan: typing.List[Slice]) -> None:
    """Ensure every declared dependency appears earlier in the list.

    Raises:
        ValueError: If a dependency is missing or appears later.
    """
    seen: typing.Set[str] = set()
    for idx, slice_ in enumerate(plan):
        for dep in slice_.get('depends_on', []):
            if dep not in seen:
                raise ValueError(f"Slice '{slice_['id']}' depends on unknown or future slice '{dep}'.")
        seen.add(slice_['id'])

def _check_rollback(plan: typing.List[Slice]) -> None:
    """Ensure each slice defines a non‑empty rollback command.

    Raises:
        ValueError: If a rollback command is missing or empty.
    """
    for slice_ in plan:
        rollback = slice_.get('rollback')
        if not isinstance(rollback, str) or not rollback.strip():
            raise ValueError(f"Slice '{slice_['id']}' lacks a valid rollback command.")

def validate_migration_plan(plan: typing.List[Slice]) -> None:
    """Validate a migration plan.

    The function checks:
    1. The plan is a list of dictionaries with required keys.
    2. All dependencies are satisfied and appear earlier.
    3. Every slice provides a rollback command.

    Args:
        plan: List of slice dictionaries.

    Raises:
        TypeError: If ``plan`` is not a list.
        ValueError: If any validation rule fails.
    """
    if not isinstance(plan, list):
        raise TypeError('Plan must be a list of slice dictionaries.')
    required_keys = {'id', 'depends_on', 'rollback'}
    for slice_ in plan:
        if not isinstance(slice_, dict):
            raise TypeError('Each slice must be a dictionary.')
        if not required_keys.issubset(slice_.keys()):
            raise ValueError(f"Slice {slice_} missing required keys.")
    _check_dependencies(plan)
    _check_rollback(plan)

if __name__ == '__main__':
    # Fixture example plan (valid)
    example_plan = [
        {'id': 'slice-1', 'depends_on': [], 'rollback': 'undo‑slice‑1'},
        {'id': 'slice-2', 'depends_on': ['slice-1'], 'rollback': 'undo‑slice‑2'},
        {'id': 'slice-3', 'depends_on': ['slice-2'], 'rollback': 'undo‑slice‑3'},
    ]
    try:
        validate_migration_plan(example_plan)
    except Exception as exc:
        print(f'Validation error: {exc}')
    else:
        print('Plan is valid')
