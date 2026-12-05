import unittest
import xml.etree.ElementTree as ET

from check_profile_security import validate_svg
from render_domainguard_card import render

class VerificationCardTests(unittest.TestCase):
    def test_success(self):
        svg = render("success", "317", "65", "91.6", "2026-12-05")
        validate_svg(svg)
        self.assertIn(">382<", svg)
        self.assertIn(">92%<", svg)
        self.assertIn("2026-12-05", svg)
        self.assertNotIn("@TOTAL@", svg)

    def test_failure(self):
        svg = render("failure", date="2026-12-05")
        validate_svg(svg)
        self.assertIn("verification failed", svg)
        self.assertIn(">N/A<", svg)

    def test_invalid_metrics(self):
        for p, j, c in [("-1", "65", "92"), ("317", "0", "92"),
                         ("317", "65", "101"), ("317", "65", "nan"),
                         ("<script>", "65", "92")]:
            with self.subTest(p=p, j=j, c=c):
                with self.assertRaises(ValueError):
                    render("success", p, j, c, "2026-12-05")

    def test_date_injection(self):
        with self.assertRaises(ValueError):
            render("success", "1", "1", "92", "<script>")

    def test_unsafe_svg(self):
        for fragment in [
            "<script/>", '<image href="https://example.invalid/image"/>',
            '<g onclick="alert(1)"/>', '<foreignObject/>',
            '<animate attributeName="href" values="https://example.invalid"/>',
            '<style>@import "https://example.invalid/a.css";</style>',
        ]:
            with self.subTest(fragment=fragment):
                with self.assertRaises(ValueError):
                    validate_svg('<svg xmlns="http://www.w3.org/2000/svg">' + fragment + "</svg>")
        with self.assertRaises(ValueError):
            validate_svg('<!DOCTYPE svg><svg xmlns="http://www.w3.org/2000/svg"/>')

    def test_safe_svg(self):
        validate_svg('<svg xmlns="http://www.w3.org/2000/svg"><g fill="url(#local)"/></svg>')

if __name__ == "__main__":
    unittest.main()
