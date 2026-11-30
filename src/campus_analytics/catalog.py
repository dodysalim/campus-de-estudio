"""Build an aggregate catalog from the campus course page metadata."""
from __future__ import annotations
import argparse, csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
OUT = ROOT / "data" / "processed"
FIELDS = ["course_id", "title", "source_path", "blocks", "topics", "questions", "multiple_choice_questions", "exercises", "exam", "exam_only", "html_bytes"]

def read_page(path: Path) -> dict:
    source = path.read_text(encoding="utf-8")
    marker = "const PAGE="
    start = source.index(marker) + len(marker)
    decoder = json.JSONDecoder()
    try:
        page, _ = decoder.raw_decode(source[start:])
    except json.JSONDecodeError:
        # A legacy page contains JavaScript-only backslash escapes in text fields.
        payload = source[start:]
        payload = re.sub(r"(?<!\\)\\(?![\\\"/bfnrtu])", r"\\\\", payload)
        page, _ = decoder.raw_decode(payload)
    return page

def build_rows() -> list[dict]:
    rows = []
    for path in sorted(WEB.glob("*.html")):
        if "const PAGE=" not in path.read_text(encoding="utf-8"):
            continue
        page = read_page(path)
        blocks = page.get("blocks") or []
        topics = [topic for block in blocks for topic in (block.get("topics") or [])]
        rows.append({
            "course_id": str(page.get("key") or path.stem), "title": str(page.get("title") or path.stem),
            "source_path": f"web/{path.name}", "blocks": len(blocks), "topics": len(topics),
            "questions": sum(bool(topic.get("q")) for topic in topics),
            "multiple_choice_questions": sum(bool(topic.get("o")) for topic in topics),
            "exercises": sum(len(topic.get("ej") or []) for topic in topics),
            "exam": bool(page.get("exam")), "exam_only": bool(page.get("examOnly")),
            "html_bytes": path.stat().st_size,
        })
    return sorted(rows, key=lambda row: row["course_id"])

def render(rows: list[dict]) -> tuple[str, str]:
    from io import StringIO
    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader(); writer.writerows(rows)
    csv_text = stream.getvalue()
    json_text = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    return csv_text, json_text

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="write CSV and JSON catalog")
    group.add_argument("--check", action="store_true", help="fail if committed catalog is stale")
    args = parser.parse_args()
    rows = build_rows()
    if not rows:
        raise SystemExit("No course PAGE metadata found in web/*.html")
    csv_text, json_text = render(rows)
    files = {OUT / "course_catalog.csv": csv_text, OUT / "course_catalog.json": json_text}
    if args.build:
        OUT.mkdir(parents=True, exist_ok=True)
        for path, content in files.items(): path.write_text(content, encoding="utf-8", newline="")
        print(f"Generated catalog: {len(rows)} courses, {OUT.relative_to(ROOT)}")
        return 0
    stale = [str(path.relative_to(ROOT)) for path, content in files.items() if not path.exists() or path.read_text(encoding="utf-8") != content]
    if stale:
        raise SystemExit("Catalog is stale; regenerate with python -m campus_analytics.catalog --build: " + ", ".join(stale))
    print(f"Catalog is current: {len(rows)} courses")
    return 0
if __name__ == "__main__": raise SystemExit(main())
