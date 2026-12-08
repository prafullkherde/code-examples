import unittest
from unittest.mock import patch
import random

from src.example import (
    Board,
    legal_moves,
    apply_move,
    winner,
    mcts_move,
)

class TestMCTS(unittest.TestCase):
    def setUp(self):
        # Ensure deterministic randomness for each test
        random.seed(42)

    def test_forced_win_is_found(self):
        # X to move, can win by completing the top row at index 2
        board = (1, 1, 0, -1, -1, 0, 0, 0, 0)  # X=1, O=-1
        move = mcts_move(board, 1, n_iter=400)
        self.assertEqual(move, 2, "MCTS should select the winning move 2")

    def test_full_board_returns_none(self):
        board = (1, -1, 1, 1, -1, -1, -1, 1, 1)  # No empty cells
        self.assertIsNone(mcts_move(board, 1), "No moves possible on a full board")

    def test_randomness_is_isolated(self):
        # Patch random.choice to force a specific rollout path and verify back‑propagation works
        board = (0, 0, 0, 0, 0, 0, 0, 0, 0)
        with patch('random.choice', side_effect=[0, 1, 2, 3, 4, 5, 6, 7, 8]):
            move = mcts_move(board, 1, n_iter=1)
        # With only one rollout the move should be the first chosen by the patched choice
        self.assertEqual(move, 0)

    def test_winner_detection(self):
        self.assertEqual(winner((1, 1, 1, 0, 0, 0, 0, 0, 0)), 1)
        self.assertEqual(winner((-1, -1, -1, 0, 0, 0, 0, 0, 0)), -1)
        self.assertEqual(winner((1, -1, 1, -1, 1, -1, -1, 1, -1)), 0)
        self.assertIsNone(winner((1, 0, -1, 0, 1, 0, -1, 0, 0)))

if __name__ == '__main__':
    unittest.main()
