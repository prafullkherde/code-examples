import unittest
from src.example import process

class TestProcess(unittest.TestCase):
    def test_valid_prompt(self):
        result = process("hello world")
        self.assertEqual(result["input_ids"], [1, 2])
        self.assertEqual(result["generated_ids"], [2, 1])
        self.assertEqual(result["output"], "world hello")

    def test_unknown_token(self):
        result = process("unknown hello")
        self.assertEqual(result["input_ids"], [0, 1])
        self.assertEqual(result["generated_ids"], [1, 0])
        self.assertEqual(result["output"], "hello <unk>")

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            process(123)

if __name__ == "__main__":
    unittest.main()
