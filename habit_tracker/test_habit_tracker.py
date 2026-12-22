"""Tests for habit_tracker."""
import tempfile
import unittest
from datetime import date
from pathlib import Path
import habit_tracker as ht


class HabitTrackerTests(unittest.TestCase):
    def test_streaks(self):
        dates = ["2026-12-20", "2026-12-21", "2026-12-22", "2026-12-18"]
        self.assertEqual(ht.longest_streak(dates), 3)
        self.assertEqual(ht.current_streak(dates, date(2026, 12, 22)), 3)
        self.assertEqual(ht.current_streak(dates, date(2026, 12, 25)), 0)

    def test_save_load(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "log.json"
            ht.save(path, {"dates": ["2026-12-22"]})
            self.assertEqual(ht.load(path)["dates"], ["2026-12-22"])


if __name__ == "__main__":
    unittest.main()
