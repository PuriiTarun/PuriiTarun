"""Render the profile's DomainGuard card from validated CI outputs."""
import datetime
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "assets/projects/domainguard.template.svg"
OUTPUT = ROOT / "assets/projects/domainguard.svg"

def render(status, python_count=None, js_count=None, coverage=None, date=None):
    date = date or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    date = datetime.date.fromisoformat(date).isoformat()
    if status == "success":
        p, j, c = int(python_count), int(js_count), float(coverage)
        if not (0 < p < 100000 and 0 < j < 100000 and 0 <= c <= 100):
            raise ValueError("Invalid verification results")
        percent = round(c)
        total = str(p + j)
        values = {
            "TITLE": f"{total} passing tests, {percent}% Python coverage, checked {date}",
            "TOTAL": total, "LABEL": "passing tests", "COVERAGE": f"{percent}%",
            "COVERAGE_LABEL": "Python coverage", "BAR": f"{208 * c / 100:.2f}",
            "DETAIL": f"{p} PY / {j} JS  |  {date}", "ACCENT": "#78e2c0",
            "MARK": "M6 11L9 14L15 8", "SIZE": "39" if len(total) <= 4 else "27",
        }
    else:
        values = {
            "TITLE": f"Latest verification unsuccessful on {date}; see workflow logs",
            "TOTAL": "CHECK", "LABEL": "verification failed", "COVERAGE": "N/A",
            "COVERAGE_LABEL": "Not verified", "BAR": "0",
            "DETAIL": f"SEE CI LOGS  |  {date}", "ACCENT": "#efb0a9",
            "MARK": "M7 7L14 14 M14 7L7 14", "SIZE": "25",
        }
    svg = TEMPLATE.read_text(encoding="utf-8")
    for key, value in values.items():
        svg = svg.replace(f"@{key}@", value)
    if any(f"@{key}@" in svg for key in values):
        raise ValueError("Unresolved SVG template value")
    return svg

if __name__ == "__main__":
    OUTPUT.write_text(render(os.environ["CHECK_STATUS"], os.getenv("PY_COUNT"),
                             os.getenv("JS_COUNT"), os.getenv("COVERAGE")), encoding="utf-8")
