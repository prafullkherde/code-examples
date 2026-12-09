import unittest
import random
from src.example import GridWorld, SARSA, run_policy

class TestSARSA(unittest.TestCase):
    def setUp(self):
        # Fixed seed for reproducibility
        random.seed(42)
        self.env = GridWorld()
        self.agent = SARSA(self.env.n_states, self.env.n_actions)

    def test_act_greedy(self):
        # With eps=0 the agent must pick the argmax action
        # Initialise Q with distinct values for state 0
        self.agent.Q[0] = [0.1, 0.5, 0.3, 0.2]
        action = self.agent.act(0, eps=0.0)
        self.assertEqual(action, 1)  # index of max value 0.5

    def test_update_terminal(self):
        # When done=True the target should be just the immediate reward
        s, a = 0, 0
        r = -10.0
        s2, a2 = 0, 0  # values ignored because done=True
        self.agent.update(s, a, r, s2, a2, done=True)
        # Q should have moved towards -10 with learning rate alpha=0.5
        self.assertAlmostEqual(self.agent.Q[s][a], -5.0)

    def test_learning_improves_over_random(self):
        # Train for a modest number of episodes
        self.agent.fit(self.env, episodes=300)
        greedy = lambda s: self.agent._argmax(self.agent.Q[s])
        random_pi = lambda s: random.randrange(self.env.n_actions)
        # Evaluate each policy over multiple rollouts
        greedy_returns = [run_policy(self.env, greedy)[0] for _ in range(50)]
        random_returns = [run_policy(self.env, random_pi)[0] for _ in range(50)]
        self.assertTrue(sum(greedy_returns) / len(greedy_returns) >
                        sum(random_returns) / len(random_returns))

    def test_boundary_no_steps(self):
        # If max_steps=0 the policy should return zero reward and zero steps
        total, steps = run_policy(self.env, lambda s: 0, max_steps=0)
        self.assertEqual(total, 0.0)
        self.assertEqual(steps, 0)

if __name__ == '__main__':
    unittest.main()
