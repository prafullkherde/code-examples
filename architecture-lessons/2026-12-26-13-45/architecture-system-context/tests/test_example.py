# tests/test_example.py
import unittest
from src.example import Actor, System, Relationship, Context, describe_context

class TestC4Context(unittest.TestCase):
    def setUp(self) -> None:
        self.ctx = Context()
        self.ctx.add_actor(Actor(name="User", owner="Business"))
        self.ctx.add_system(System(name="App", owner="Engineering", description="Main application"))
        self.ctx.add_relationship(Relationship(source="User", target="App", verb="uses"))

    def test_render_contains_all_parts(self):
        output = describe_context(self.ctx)
        self.assertIn("Actors:", output)
        self.assertIn("- User (owner: Business)", output)
        self.assertIn("Systems:", output)
        self.assertIn("- App: Main application (owner: Engineering)", output)
        self.assertIn("Relationships:", output)
        self.assertIn("- User uses App", output)

    def test_deterministic_ordering(self):
        # Add another actor to test sorting
        self.ctx.add_actor(Actor(name="Admin", owner="Business"))
        output = describe_context(self.ctx)
        # Admin should appear before User alphabetically
        self.assertRegex(output, r"Actors:\n\s+- Admin.*\n\s+- User")

if __name__ == "__main__":
    unittest.main()
