"""Public README and deployed-site smoke checks; fail loudly on bad responses."""
from pathlib import Path
from urllib.request import Request, urlopen
import re
from defusedxml import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
ASSET_RE = re.compile(r'(?:src|href)="(\./assets/[^"#?]+)"')


def main():
    assets = ASSET_RE.findall(README)
    if not assets:
        raise AssertionError("No local README assets discovered")
    for relative in assets:
        path = ROOT / relative.removeprefix("./")
        if not path.is_file():
            raise AssertionError(f"README references missing asset: {relative}")
        if path.suffix == ".svg":
            ET.parse(path)
    badge = (ROOT / "assets/public-repos.svg").read_text(encoding="utf-8")
    if "invalid" in badge.lower():
        raise AssertionError("Invalid public repository badge")
    request = Request(
        "https://domainguard-check.vercel.app/",
        headers={"User-Agent": "DomainGuard-profile-health-check/1.0"},
    )
    with urlopen(request, timeout=20) as response:  # nosec B310 - fixed HTTPS URL
        if response.status != 200:
            raise AssertionError(f"Hosted DomainGuard HTTP {response.status}")
        body = response.read(400000).decode("utf-8", errors="replace")
    if "DomainGuard" not in body:
        raise AssertionError("Hosted DomainGuard page missing expected product name")
    print(f"README assets ({len(assets)}) and deployed DomainGuard page validated")


if __name__ == "__main__":
    main()
