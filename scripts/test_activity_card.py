import datetime as dt
import unittest
from render_activity_card import PublicCalendar, stats, render, validate_days
from check_profile_security import validate_svg

class ActivityTests(unittest.TestCase):
    def test_streak_and_grace_today(self):
        first=dt.date(2025,12,29)
        counts={first+dt.timedelta(days=i):n for i,n in enumerate([4,1,2,0,5,2,0])}
        today=max(counts)
        result=stats(counts,today)
        self.assertEqual(result["total"],14)
        self.assertEqual(result["longest"],3)
        self.assertEqual(result["current"],2)
        self.assertEqual(result["current_end"],"2026-01-03")
        self.assertEqual(result["first"],"2025-12-29")
        svg=render(result)
        validate_svg(svg)
        for value in ("Total Contributions","Current Streak","Longest Streak","Dec 29, 2025 - Present","Jan 2 - Jan 3","0 0 495 195"):
            self.assertIn(value,svg)

    def test_gap_rejected(self):
        today=dt.date(2026,12,5)
        with self.assertRaises(ValueError):
            stats({today-dt.timedelta(days=2):1,today:1},today)
        with self.assertRaises(ValueError):
            validate_days({today:1},today-dt.timedelta(days=1),today,today-dt.timedelta(days=1))

    def test_public_tooltips(self):
        parser=PublicCalendar()
        parser.feed('<td class="ContributionCalendar-day" data-date="2026-12-04" id="a"></td><td class="ContributionCalendar-day" data-date="2026-12-05" id="b"></td><tool-tip for="a">1,234 contributions on December 4th.</tool-tip><tool-tip for="b">No contributions on December 5th.</tool-tip>')
        self.assertEqual(parser.counts(),{dt.date(2026,12,4):1234,dt.date(2026,12,5):0})

if __name__=="__main__":
    unittest.main()
