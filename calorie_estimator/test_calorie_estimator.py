"""Tests for calorie_estimator."""
import unittest
import calorie_estimator as ce


class CalorieTests(unittest.TestCase):
    def test_bmr(self):
        self.assertAlmostEqual(ce.bmr(70, 175, 30, "male"), 1648.75)
        self.assertAlmostEqual(ce.bmr(70, 175, 30, "female"), 1482.75)

    def test_goal_adjustments(self):
        m = ce.target(70, 175, 30, "male", "moderate", "maintain")
        self.assertAlmostEqual(ce.target(70, 175, 30, "male", "moderate", "cut"), m - 500)
        with self.assertRaises(ValueError):
            ce.target(70, 175, 30, "male", "unknown")


if __name__ == "__main__":
    unittest.main()
