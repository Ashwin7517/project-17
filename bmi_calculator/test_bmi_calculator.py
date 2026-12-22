"""Tests for bmi_calculator."""
import unittest
import bmi_calculator as bm


class BmiTests(unittest.TestCase):
    def test_bmi_and_category(self):
        self.assertAlmostEqual(bm.bmi(70, 1.75), 22.857, places=2)
        self.assertEqual(bm.category(22.857), "Normal")
        self.assertEqual(bm.category(31), "Obese")

    def test_healthy_range(self):
        lo, hi = bm.healthy_weight_range(2.0)
        self.assertAlmostEqual(lo, 74.0)
        self.assertAlmostEqual(hi, 99.6)


if __name__ == "__main__":
    unittest.main()
