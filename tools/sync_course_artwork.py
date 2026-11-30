#!/usr/bin/env python3
"""Materialize the existing PAGE.deco SVG artwork used on the course cards."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from campus_analytics.catalog import WEB, read_page  # noqa: E402

OUTPUT = WEB / "assets" / "images" / "courses"


def artwork_files() -> dict[Path, str]:
    files: dict[Path, str] = {}
    for page_path in sorted(WEB.glob("*.html")):
        source = page_path.read_text(encoding="utf-8")
        if "const PAGE=" not in source:
            continue
        artwork = read_page(page_path).get("deco")
        if not isinstance(artwork, str) or not artwork.startswith("<svg ") or "</svg>" not in artwork:
            raise ValueError(f"{page_path.name}: missing static PAGE.deco SVG")
        lowered = artwork.lower()
        if any(forbidden in lowered for forbidden in ("<script", "href=", "url(", "foreignobject")):
            raise ValueError(f"{page_path.name}: PAGE.deco must remain a self-contained static SVG")
        standalone = artwork.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        files[OUTPUT / f"{page_path.stem}.svg"] = standalone.replace('class="deco"', 'class="course-illustration"')
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", action="store_true", help="write the course SVG assets")
    mode.add_argument("--check", action="store_true", help="check committed assets against PAGE.deco")
    args = parser.parse_args()
    files = artwork_files()
    if args.build:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for path, content in files.items():
            path.write_text(content, encoding="utf-8", newline="")
        print(f"Generated course artwork: {len(files)} SVG files")
        return 0
    stale = [str(path.relative_to(ROOT)) for path, content in files.items() if not path.exists() or path.read_text(encoding="utf-8") != content]
    if stale:
        raise SystemExit("Course artwork is stale; run python tools/sync_course_artwork.py --build: " + ", ".join(stale))
    print(f"Course artwork is current: {len(files)} SVG files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
