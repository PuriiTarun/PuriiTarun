"""Generate a first-party, static GitHub repository-count badge.

Only validated GitHub API integers are rendered. API outages fail the refresh
rather than replacing the last good badge with an "invalid" status.
"""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "assets" / "public-repos.svg"
API = "https://api.github.com/users/PuriiTarun"


def render(count):
    if type(count) is not int or not 0 <= count <= 100000:
        raise ValueError("GitHub public_repos must be a reasonable nonnegative integer")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="136" height="20" '
            f'viewBox="0 0 136 20" role="img" aria-label="Public repos: {count}">'
            '<rect width="136" height="20" rx="3" fill="#101827"/>'
            '<rect x="105" width="31" height="20" rx="3" fill="#237b83"/>'
            '<path d="M105 0h3v20h-3z" fill="#237b83"/>'
            '<g font-family="Arial,Helvetica,sans-serif" font-size="11" '
            'text-anchor="middle" fill="#fff">'
            '<text x="53" y="14">Public repos</text>'
            f'<text x="120" y="14">{count}</text></g></svg>\n')


def main():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "PuriiTarun-profile-badge"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(API, headers=headers), timeout=15) as response:  # nosec B310 - fixed HTTPS API endpoint
        result = json.load(response)
    svg = render(result["public_repos"])
    from defusedxml import ElementTree as ET
    ET.fromstring(svg)
    DEST.write_text(svg, encoding="utf-8")
    print(f"Updated public repo count to {result['public_repos']}")


if __name__ == "__main__":
    main()
