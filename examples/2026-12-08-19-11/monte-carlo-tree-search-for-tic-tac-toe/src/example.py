import random
import math
from typing import List, Optional, Tuple

Board = Tuple[int, ...]  # 9‑cell Tic‑Tac‑Toe board, values: 1 (X), -1 (O), 0 (empty)

LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),
]


def legal_moves(board: Board) -> List[int]:
    """Return indices of empty cells on the board."""
    return [i for i, v in enumerate(board) if v == 0]


def apply_move(board: Board, move: int, player: int) -> Board:
    """Return a new board with *player* placed at *move*.

    The original board tuple is not modified.
    """
    b = list(board)
    b[move] = player
    return tuple(b)


def winner(board: Board) -> Optional[int]:
    """Return +1 if X wins, -1 if O wins, 0 for a draw, or ``None`` if the game is ongoing."""
    for a, b, c in LINES:
        if board[a] != 0 and board[a] == board[b] == board[c]:
            return board[a]
    return 0 if 0 not in board else None


class Node:
    def __init__(self, board: Board, player: int, parent: Optional["Node"], move: Optional[int]):
        self.board = board
        self.player = player  # player to move at this node
        self.parent = parent
        self.move = move  # move that led to this node (None for root)
        self.children: List[Node] = []
        self.untried: List[int] = legal_moves(board) if winner(board) is None else []
        self.N = 0  # visit count
        self.W = 0.0  # total win value from the perspective of the player who moved *into* this node

    def ucb(self, c: float) -> float:
        """Upper‑Confidence‑Bound for tree policy.

        ``self.W / self.N`` is the exploitation term, ``c * sqrt(log(parent.N) / self.N)`` the exploration term.
        """
        if self.N == 0:
            return float("inf")
        return self.W / self.N + c * math.sqrt(math.log(self.parent.N) / self.N)


def rollout(board: Board, player: int) -> int:
    """Play random moves until the game ends and return the winner (+1, -1 or 0)."""
    while True:
        w = winner(board)
        if w is not None:
            return w
        moves = legal_moves(board)
        move = random.choice(moves)
        board = apply_move(board, move, player)
        player = -player


def mcts_move(board: Board, player: int, n_iter: int = 200, c: float = 1.4) -> Optional[int]:
    """Return the best move found by MCTS.

    If the board is full (no legal moves) ``None`` is returned.
    """
    if not legal_moves(board):
        return None
    root = Node(board, player, None, None)
    for _ in range(n_iter):
        # 1. Selection
        node = root
        while node.untried == [] and node.children:
            node = max(node.children, key=lambda n: n.ucb(c))
        # 2. Expansion
        if node.untried:
            m = random.choice(node.untried)
            node.untried.remove(m)
            child_board = apply_move(node.board, m, node.player)
            child = Node(child_board, -node.player, node, m)
            node.children.append(child)
            node = child
        # 3. Simulation
        result = rollout(node.board, node.player)
        # 4. Back‑propagation
        while node is not None:
            node.N += 1
            # The win value is from the viewpoint of the player who *made* the move to reach this node
            mover = -node.player
            if result == mover:
                node.W += 1.0
            elif result == 0:
                node.W += 0.5
            # else: loss adds 0
            node = node.parent
    # Choose the child visited most often
    best_child = max(root.children, key=lambda n: n.N)
    return best_child.move


def _demo():
    # Simple demonstration when the module is run directly
    board = (1, 1, 0, -1, -1, 0, 0, 0, 0)  # X can win by playing at index 2
    move = mcts_move(board, 1, n_iter=500)
    print(f"Chosen move: {move}")


if __name__ == "__main__":
    random.seed(0)
    _demo()
