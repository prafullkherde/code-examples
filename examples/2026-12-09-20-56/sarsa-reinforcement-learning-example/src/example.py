import random
from typing import Callable, Tuple, List


class GridWorld:
    """Deterministic grid‑world environment.

    The grid is square of ``size`` cells. The agent starts at ``start`` and must reach
    ``goal`` while avoiding ``pit``. Moving off the grid leaves the agent in the same
    cell. Each step costs -1, reaching the goal yields +10, falling into the pit yields
    -10 and terminates the episode.
    """

    def __init__(self, size: int = 5, start: Tuple[int, int] = (0, 0),
                 goal: Tuple[int, int] = (4, 4), pit: Tuple[int, int] = (2, 2)):
        self.size = size
        self.start = start
        self.goal = goal
        self.pit = pit
        self.n_states = size * size
        self.n_actions = 4  # 0=up, 1=down, 2=left, 3=right

    def _to_index(self, rc: Tuple[int, int]) -> int:
        """Convert (row, col) to a single integer state index."""
        r, c = rc
        return r * self.size + c

    def reset(self) -> int:
        return self._to_index(self.start)

    def step(self, state: int, action: int) -> Tuple[int, float, bool]:
        r, c = divmod(state, self.size)
        if action == 0:   # up
            r -= 1
        elif action == 1:  # down
            r += 1
        elif action == 2:  # left
            c -= 1
        else:              # right
            c += 1
        # Keep within bounds
        r = max(0, min(r, self.size - 1))
        c = max(0, min(c, self.size - 1))
        rc = (r, c)
        if rc == self.goal:
            return self._to_index(rc), 10.0, True
        if rc == self.pit:
            return self._to_index(rc), -10.0, True
        return self._to_index(rc), -1.0, False


class SARSA:
    """Simple SARSA learner using a plain Python Q‑table.

    Parameters
    ----------
    n_states: int
        Number of states in the environment.
    n_actions: int
        Number of possible actions per state.
    alpha: float, default 0.5
        Learning rate.
    gamma: float, default 0.95
        Discount factor.
    """

    def __init__(self, n_states: int, n_actions: int, alpha: float = 0.5, gamma: float = 0.95):
        self.Q: List[List[float]] = [[0.0 for _ in range(n_actions)] for _ in range(n_states)]
        self.alpha = alpha
        self.gamma = gamma

    def _argmax(self, values: List[float]) -> int:
        """Return the index of the maximum value (first occurrence on ties)."""
        max_val = max(values)
        return values.index(max_val)

    def act(self, state: int, eps: float) -> int:
        """Epsilon‑greedy action selection.

        With probability ``eps`` a random action is returned, otherwise the action
        with the highest Q‑value for the given ``state`` is chosen.
        """
        if random.random() < eps:
            return random.randrange(len(self.Q[state]))
        return self._argmax(self.Q[state])

    def update(self, s: int, a: int, r: float, s2: int, a2: int, done: bool) -> None:
        """Perform the SARSA TD update for a single transition."""
        target = r if done else r + self.gamma * self.Q[s2][a2]
        self.Q[s][a] += self.alpha * (target - self.Q[s][a])

    def fit(self, env: GridWorld, episodes: int = 600, max_steps: int = 100) -> "SARSA":
        """Train the agent on *env* for ``episodes`` episodes.

        An epsilon schedule linearly anneals from 1.0 to a minimum of 0.05.
        """
        for ep in range(episodes):
            eps = max(0.05, 1.0 - ep / (0.7 * episodes))
            s = env.reset()
            a = self.act(s, eps)
            done = False
            steps = 0
            while not done and steps < max_steps:
                s2, r, done = env.step(s, a)
                a2 = self.act(s2, eps)
                self.update(s, a, r, s2, a2, done)
                s, a = s2, a2
                steps += 1
        return self


def run_policy(env: GridWorld, policy: Callable[[int], int], max_steps: int = 100) -> Tuple[float, int]:
    """Execute *policy* in *env* and return (total_reward, steps_taken)."""
    s = env.reset()
    total = 0.0
    steps = 0
    done = False
    while not done and steps < max_steps:
        a = policy(s)
        s, r, done = env.step(s, a)
        total += r
        steps += 1
    return total, steps


if __name__ == "__main__":
    random.seed(0)
    env = GridWorld()
    agent = SARSA(env.n_states, env.n_actions).fit(env, episodes=600)

    greedy = lambda s: agent._argmax(agent.Q[s])
    random_pi = lambda s: random.randrange(env.n_actions)

    rand_returns = [run_policy(env, random_pi)[0] for _ in range(200)]
    base_return = sum(rand_returns) / len(rand_returns)

    g_return, g_steps = run_policy(env, greedy)

    opt_steps = abs(env.goal[0] - env.start[0]) + abs(env.goal[1] - env.start[1])
    opt_return = 10.0 - (opt_steps - 1) * 1.0

    print(f"Random policy   -> avg return: {base_return:6.2f}")
    print(f"Learned greedy  ->     return: {g_return:6.2f}  in {g_steps} steps")
    print(f"Optimal (hand)  ->     return: {opt_return:6.2f}  in {opt_steps} steps")
    print("Beats random baseline:", g_return > base_return)
    print("Reached goal optimally:", g_steps == opt_steps and g_return == opt_return)
