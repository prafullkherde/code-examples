# Monte Carlo Tree Search for Tic‑Tac‑Toe

## Learning aim
Teach the fundamental algorithmic concept of **Monte Carlo Tree Search (MCTS)** by implementing a tiny, self‑contained version that can play Tic‑Tac‑Toe.  The learner will see how selection, expansion, simulation (rollout) and back‑propagation are combined to choose a move.

## Fundamentals
MCTS builds a search tree while it runs:
1. **Selection** – start at the root and follow the child with the highest Upper‑Confidence‑Bound (UCB) value until a node with untried moves is reached.
2. **Expansion** – pick one of the untried moves, create a child node and add it to the tree.
3. **Simulation** – from the new node play random moves until the game ends.
4. **Back‑propagation** – propagate the result back up the path, updating visit counts and win scores.

After many iterations the most‑visited child of the root is returned as the chosen move.

## How the code works
* `legal_moves(board)` – returns indices of empty squares.
* `apply_move(board, move, player)` – returns a new board tuple with the move applied.
* `winner(board)` – detects a win, a draw or that the game is still ongoing.
* `Node` – stores a board, which player is to move, parent/children, the move that led to the node, a list of untried moves, visit count `N` and total win value `W`.
* `ucb(node, c)` – computes the UCB1 score used during selection.
* `rollout(board, player)` – plays random moves until the game ends and returns the winner (+1, -1 or 0 for draw).
* `mcts_move(board, player, n_iter=200, c=1.4)` – runs the four MCTS phases `n_iter` times and returns the move belonging to the most‑visited child of the root.

The implementation deliberately avoids external libraries – only `random`, `math` and the Python standard library are used – so it can be run anywhere.

## Folder structure
```
.
├── README.md          # this file
├── src
│   └── example.py     # MCTS implementation
└── tests
    ├── __init__.py   # makes the folder a package
    └── test_example.py  # unit tests for the implementation
```

## Requirements
* Python 3.11 or newer
* No third‑party packages are required
* No API key or network access is needed

## Run the example
```bash
python -m src.example
```
The module contains a tiny demo that prints the move chosen for a simple board.

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Expected result
The demo prints a single integer (the chosen move).  The test suite reports **OK** indicating that:
* MCTS finds a forced winning move.
* When the board is full, `mcts_move` returns `None`.
* The algorithm behaves deterministically when the random generator is seeded.

## Try changing it
* Reduce `n_iter` and observe the move quality drop.
* Increase the exploration constant `c` and see more varied moves.
* Replace the random rollout with a simple heuristic and compare results.

---
**Upstream repository:** https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning
**Selected folder:** https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning/tree/main/tutorials/miscellaneous-applications/monte-carlo-tree-search-algorithm
---

## Phase 1 source references
- Repository: [amitshekhariitbhu/build-your-own-x-machine-learning](https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning)
- Selected source folder: [`tutorials/miscellaneous-applications/monte-carlo-tree-search-algorithm`](https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning/tree/main/tutorials/miscellaneous-applications/monte-carlo-tree-search-algorithm)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
