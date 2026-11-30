import unittest

from app.recommendation.compatibility_engine import CompatibilityEngine


class CompatibilityEnginePreferenceTests(unittest.TestCase):
    def setUp(self):
        self.engine = CompatibilityEngine()
        self.womens_wedding_item = "ajio_467147176"

    def test_explicit_regional_style_does_not_fall_back_to_mismatched_outfit(self):
        outfit, candidates = self.engine.get_ranked_outfits(
            retrieved_ids=[self.womens_wedding_item],
            intent={
                "gender": "female",
                "occasion": "wedding",
                "region_style": "European-inspired"
            },
            query="European-inspired wedding outfit"
        )

        self.assertIsNone(outfit)
        self.assertEqual(len(candidates), 1)
        self.assertFalse(candidates[0]["is_exact"])
        self.assertIn(
            "regional style: European-inspired",
            candidates[0]["unmet_preferences"]
        )

    def test_catalogue_outfit_is_returned_when_explicit_constraints_match(self):
        outfit, _ = self.engine.get_ranked_outfits(
            retrieved_ids=[self.womens_wedding_item],
            intent={
                "gender": "female",
                "occasion": "wedding",
                "style_preferences": ["Banarasi"],
                "colors": ["red"],
                "max_budget_inr": 6000
            }
        )

        self.assertIsNotNone(outfit)
        self.assertEqual(outfit["outfit_id"], "outfit W5")

    def test_budget_is_enforced_against_total_outfit_price(self):
        outfit, candidates = self.engine.get_ranked_outfits(
            retrieved_ids=[self.womens_wedding_item],
            intent={
                "gender": "female",
                "occasion": "wedding",
                "max_budget_inr": 4000
            }
        )

        self.assertIsNone(outfit)
        self.assertIn(
            "budget: up to INR 4000",
            candidates[0]["unmet_preferences"]
        )


if __name__ == "__main__":
    unittest.main()
