# SARSA Reinforcement Learning Example

## Learning aim
Teach the fundamentals of the **SARSA (State‑Action‑Reward‑State‑Action) on‑policy reinforcement learning algorithm**. The example shows how an agent can learn a policy for navigating a simple deterministic grid‑world by updating its action‑value estimates from experience.

## Fundamentals
- **MDP (Markov Decision Process)**: The grid world provides states, actions, transition dynamics, and rewards.
- **Action‑value function Q(s, a)**: Stores the expected return of taking action *a* in state *s* and then following the current policy.
- **Epsilon‑greedy exploration**: With probability *ε* the agent picks a random action, otherwise it picks the action with the highest Q‑value.
- **SARSA update**: `Q(s,a) ← Q(s,a) + α [ r + γ·Q(s',a') – Q(s,a) ]`. Unlike Q‑learning, the next action *a'* is the one actually taken (on‑policy).

## How the code works
1. **`GridWorld`** implements a tiny 5×5 deterministic environment with a start, a goal (+10 reward, terminal) and a pit (‑10 reward, terminal). Moving off the grid leaves the agent in place and each step costs ‑1.
2. **`SARSA`** maintains a Q‑table (`list` of `list` of `float`). It provides:
   - `act(state, eps)` – epsilon‑greedy action selection.
   - `update(s,a,r,s2,a2,done)` – the SARSA TD update.
   - `fit(env, episodes, max_steps)` – runs episodes, annealing ε, and updates Q.
3. **`run_policy(env, policy, max_steps)`** rolls out a given policy, returning total reward and steps taken.
4. The script (when run directly) trains the agent, compares a greedy policy derived from the learned Q‑table with a random policy, and prints the results.

## Folder structure
```
.
├─ README.md                # this file
├─ src
│   └─ example.py           # SARSA implementation and GridWorld
└─ tests
    ├─ __init__.py          # makes the folder a package
    └─ test_example.py      # unit tests for the implementation
```

## Requirements
- Python 3.11 or newer
- No external dependencies (standard library only)

## Run the example
```bash
python -m src.example
```
The script will output the random‑policy baseline, the learned greedy return, the optimal return, and simple success flags.

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Expected result
When the example script is executed you should see something similar to:
```
Random policy   -> avg return: -5.23
Learned greedy  ->     return:  6.00  in 5 steps
Optimal (hand)  ->     return:  6.00  in 5 steps
Beats random baseline: True
Reached goal optimally: True
```
Exact numbers may differ slightly because of random seeds, but the greedy policy must achieve a higher average return than the random baseline and match the optimal return for the deterministic grid.

## Try changing it
- Modify the grid size, start/goal positions, or add more pits.
- Experiment with different `alpha`, `gamma`, or exploration schedules.
- Increase `episodes` to see faster convergence, or decrease them to observe under‑learning.

---
**Upstream repository**: https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning
**Selected folder**: https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning/tree/main/tutorials/miscellaneous-applications/sarsa-algorithm

The teaching implementation in `src/example.py` is a self‑contained, pure‑Python version that mirrors the original algorithm while removing external dependencies (e.g., NumPy) for clarity.

## Phase 1 source references
- Repository: [amitshekhariitbhu/build-your-own-x-machine-learning](https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning)
- Selected source folder: [`tutorials/miscellaneous-applications/sarsa-algorithm`](https://github.com/amitshekhariitbhu/build-your-own-x-machine-learning/tree/main/tutorials/miscellaneous-applications/sarsa-algorithm)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
