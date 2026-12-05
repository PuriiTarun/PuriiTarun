"""Reject unsafe SVG features and direct email exposure in the profile README."""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SVG_NS = "{http://www.w3.org/2000/svg}"
BLOCKED_TAGS = {"script", "foreignobject", "iframe", "object", "embed", "audio", "video"}
BLOCKED_ANIMATED_ATTRIBUTES = {"href", "src", "style", "xlink:href"}

def validate_svg(source):
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)", source, re.I):
        raise ValueError("DTD or entity declaration in SVG")
    root = ET.fromstring(source)
    if root.tag != SVG_NS + "svg":
        raise ValueError("Expected SVG root")
    for element in root.iter():
        tag = element.tag.rsplit("}", 1)[-1].lower()
        if tag in BLOCKED_TAGS:
            raise ValueError("Active SVG element")
        if tag in {"animate", "set", "animatetransform", "animatemotion"}:
            attribute = element.attrib.get("attributeName", "").lower()
            if attribute.startswith("on") or attribute in BLOCKED_ANIMATED_ATTRIBUTES:
                raise ValueError("Unsafe animation target")
        for key, value in element.attrib.items():
            name = key.rsplit("}", 1)[-1].lower()
            if name.startswith("on"):
                raise ValueError("SVG event handler")
            if name in {"href", "src"} and not value.startswith("#"):
                raise ValueError("Non-local SVG reference")
            if re.search(r"javascript\s*:|@import|url\(\s*['\"]?(?!#)", value, re.I):
                raise ValueError("External or executable SVG reference")
        if tag == "style" and re.search(r"javascript\s*:|@import|url\(\s*['\"]?(?!#)", element.text or "", re.I):
            raise ValueError("Unsafe SVG style")

def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if re.search(r"mailto:|[\w.+-]+@[\w.-]+\.[a-z]{2,}", readme, re.I):
        raise ValueError("Public email address in README")
    for path in sorted((ROOT / "assets").rglob("*.svg")):
        if path.name.endswith(".template.svg"):
            continue
        validate_svg(path.read_text(encoding="utf-8"))
        print(f"Validated {path.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
