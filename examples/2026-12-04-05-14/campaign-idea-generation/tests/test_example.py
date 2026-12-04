import unittest

from src.example import create_campaign_idea


class TestCreateCampaignIdea(unittest.TestCase):
    def test_normal_case(self):
        result = create_campaign_idea("students", "boost enrollment and brand loyalty")
        self.assertEqual(
            result,
            "Campaign for students: boost enrollment and brand loyalty."
        )

    def test_whitespace_is_stripped(self):
        result = create_campaign_idea("  gamers  ", "  increase engagement  ")
        self.assertEqual(
            result,
            "Campaign for gamers: increase engagement."
        )

    def test_empty_audience_raises(self):
        with self.assertRaises(ValueError) as cm:
            create_campaign_idea("   ", "some goal")
        self.assertEqual(str(cm.exception), "target_audience must not be empty")

    def test_empty_goals_raises(self):
        with self.assertRaises(ValueError) as cm:
            create_campaign_idea("audience", "   ")
        self.assertEqual(str(cm.exception), "goals must not be empty")


if __name__ == "__main__":
    unittest.main()
