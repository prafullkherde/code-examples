import unittest
from src.example import validate_migration_plan

class TestMigrationValidator(unittest.TestCase):
    def setUp(self):
        self.valid_plan = [
            {'id': 'a', 'depends_on': [], 'rollback': 'undo-a'},
            {'id': 'b', 'depends_on': ['a'], 'rollback': 'undo-b'},
            {'id': 'c', 'depends_on': ['b'], 'rollback': 'undo-c'},
        ]
        self.invalid_dependency = [
            {'id': 'a', 'depends_on': ['nonexistent'], 'rollback': 'undo-a'},
        ]
        self.missing_rollback = [
            {'id': 'a', 'depends_on': [], 'rollback': ''},
        ]
        self.bad_structure = [
            {'id': 'a', 'depends_on': []},  # missing rollback key
        ]

    def test_valid_plan(self):
        # Should not raise any exception
        try:
            validate_migration_plan(self.valid_plan)
        except Exception as e:
            self.fail(f'validate_migration_plan raised {e} on a valid plan')

    def test_invalid_dependency(self):
        with self.assertRaises(ValueError) as ctx:
            validate_migration_plan(self.invalid_dependency)
        self.assertIn('depends on unknown', str(ctx.exception))

    def test_missing_rollback(self):
        with self.assertRaises(ValueError) as ctx:
            validate_migration_plan(self.missing_rollback)
        self.assertIn('lacks a valid rollback', str(ctx.exception))

    def test_bad_structure(self):
        with self.assertRaises(ValueError):
            validate_migration_plan(self.bad_structure)

    def test_non_list_input(self):
        with self.assertRaises(TypeError):
            validate_migration_plan('not a list')

if __name__ == '__main__':
    unittest.main()
