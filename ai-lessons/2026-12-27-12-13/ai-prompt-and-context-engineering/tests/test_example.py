import unittest
from src.example import build_prompt

class TestBuildPrompt(unittest.TestCase):
    def test_valid_prompt_within_budget(self):
        msgs = [
            {'role': 'system', 'content': 'sys'},
            {'role': 'user', 'content': 'hello'}
        ]
        result = build_prompt(msgs, max_tokens=10)
        self.assertEqual(result, msgs)

    def test_exceeds_budget_raises(self):
        msgs = [
            {'role': 'system', 'content': 'a' * 5},
            {'role': 'user', 'content': 'b' * 6}
        ]
        with self.assertRaises(ValueError) as cm:
            build_prompt(msgs, max_tokens=10)
        self.assertIn('budget exceeded', str(cm.exception))

    def test_invalid_schema_missing_key(self):
        msgs = [
            {'role': 'system', 'content': 'ok'},
            {'role': 'assistant'}  # missing content
        ]
        with self.assertRaises(ValueError) as cm:
            build_prompt(msgs, max_tokens=100)
        self.assertIn('missing required keys', str(cm.exception))

if __name__ == '__main__':
    unittest.main()
