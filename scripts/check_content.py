"""Check published prose, forbidden terms, leaked paths, built local links, outline pages, and asset slots."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SITE_BASE = "/pixel-quest-maker-docs/"

FORBIDDEN = re.compile(
    r"note that this does not guarantee|we do not claim|this is not intended to|"
    r"not necessarily|may or may not|at this time|currently does not|be aware that|"
    r"it is important to note|keep in mind|please note|disclaimer|"
    r"we cannot guarantee|should work|in most cases|"
    r"not (?:guaranteed|intended)",
    re.I,
)

FORBIDDEN_TERMS = re.compile(
    r"\b(?:drawn|painted|capture\w*|evolve\w*|evolution\w*|bestiary|pokedex|atb|spum|"
    r"pokemon|pokémon|final fantasy|dragon quest|chrono trigger|octopath|undertale|"
    r"stardew valley|vampire survivors|(?<!pixel quest )rpg maker|pixel farming|pixel tactics|survivor roguelite)\b",
    re.I,
)

LEAKS = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\/]", re.I)
OUTLINE_PAGE_RE = re.compile(r"^\|\s*`([^`]+\.md)`")
ASSET_ID_RE = re.compile(r"^\|\s*`([a-z0-9-]+)`\s*\|")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.prose = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden += 1
        data = dict(attrs)
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "a" and "name" in data:
            self.ids.add(data["name"])
        for key in ["href", "src"]:
            if key in data:
                self.links.append(data[key])

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data):
        if not self.hidden:
            self.prose.append(data)


def parse_outline_pages(outline_path: Path):
    pages = []
    for line in outline_path.read_text(encoding="utf-8-sig").splitlines():
        m = OUTLINE_PAGE_RE.match(line.strip())
        if m:
            pages.append(m.group(1))
    return pages


def parse_screenshot_ids(manifest_path: Path):
    ids = []
    for line in manifest_path.read_text(encoding="utf-8-sig").splitlines():
        m = ASSET_ID_RE.match(line.strip())
        if m:
            ids.append(m.group(1))
    return ids


def find_forbidden(text: str):
    hits = []
    for m in FORBIDDEN.finditer(text):
        hits.append(m.group(0))
    for m in FORBIDDEN_TERMS.finditer(text):
        hits.append(m.group(0))
    return hits


def main():
    errors = []
    warnings = []
    forbidden = []

    docs_en = ROOT / "docs/en"
    assets_dir = ROOT / "docs/assets"
    outline_path = ROOT / "outline.md"
    manifest_path = ROOT / "screenshots-needed.md"

    sources = (
        list(docs_en.rglob("*.md"))
        + (list(assets_dir.glob("*.svg")) if assets_dir.exists() else [])
        + [outline_path, ROOT / "README.md", manifest_path]
    )

    for path in sources:
        if not path.exists():
            errors.append(f"Missing source file: {path.relative_to(ROOT).as_posix()}")
            continue
        text = path.read_text(encoding="utf-8-sig")
        hits = find_forbidden(text)
        if hits:
            forbidden.append({"file": path.relative_to(ROOT).as_posix(), "terms": sorted(set(hits))})
        if LEAKS.search(text):
            errors.append("Public source separation: " + path.relative_to(ROOT).as_posix())

    outline_pages = parse_outline_pages(outline_path) if outline_path.exists() else []
    for rel in outline_pages:
        if not (docs_en / rel).is_file():
            errors.append(f"Missing outline page under docs/en/: {rel}")

    screenshot_ids = parse_screenshot_ids(manifest_path) if manifest_path.exists() else []
    missing_assets = []
    for asset_id in screenshot_ids:
        matches = list(assets_dir.glob(f"{asset_id}.*")) if assets_dir.exists() else []
        if not matches:
            missing_assets.append(asset_id)
            warnings.append(f"Missing asset in docs/assets/: {asset_id}")

    parsed = {}
    for path in (ROOT / "site").rglob("*.html"):
        parser = Links()
        parser.feed(path.read_text(encoding="utf-8"))
        parsed[path.resolve()] = parser
        hits = find_forbidden(" ".join(parser.prose))
        if hits:
            forbidden.append({"file": path.relative_to(ROOT).as_posix(), "terms": sorted(set(hits))})

    for path, parser in parsed.items():
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            address = unquote(url.path)
            if address.startswith(SITE_BASE):
                dest = ROOT / "site" / address[len(SITE_BASE) :]
            elif address.startswith("/"):
                continue
            else:
                dest = path.parent / address if address else path
            if dest.is_dir():
                dest = dest / "index.html"
            dest = dest.resolve()
            if not dest.exists():
                assets_site = (ROOT / "site" / "assets").resolve()
                assets_root = (ROOT / "assets").resolve()
                is_asset_img = False
                if dest.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif"}:
                    for base in (assets_site, assets_root):
                        try:
                            dest.relative_to(base)
                            is_asset_img = True
                            break
                        except ValueError:
                            pass
                if is_asset_img:
                    warnings.append(f"Missing image asset link: {path.relative_to(ROOT)} -> {link}")
                    continue
                errors.append(f"Broken local link: {path.relative_to(ROOT)} -> {link}")
                continue
            if url.fragment and dest in parsed and unquote(url.fragment) not in parsed[dest].ids:
                errors.append(f"Broken anchor: {path.relative_to(ROOT)} -> {link}")

    report = {
        "manual_pages": len(list(docs_en.rglob("*.md"))),
        "outline_pages": len(outline_pages),
        "screenshot_ids": len(screenshot_ids),
        "missing_assets_count": len(missing_assets),
        "html_pages_checked": len(parsed),
        "forbidden_hits": len(forbidden),
        "forbidden_files": forbidden,
        "warnings": warnings,
        "errors": errors,
    }
    out = ROOT / ".build/content-check.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    if warnings:
        print(f"Warnings ({len(warnings)}): missing {len(missing_assets)} image(s) in docs/assets/ (allowed until PM adds them).", file=sys.stderr)
    print(json.dumps(report, indent=2))
    return 1 if errors or forbidden else 0


if __name__ == "__main__":
    sys.exit(main())
