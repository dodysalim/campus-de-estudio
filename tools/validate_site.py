#!/usr/bin/env python3
"""Validate the static Campus site under web/ and the files linked from it."""

from __future__ import annotations

import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
MAX_GITHUB_FILE_SIZE = 100 * 1024 * 1024


class HtmlAssets(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.html_lang = False
        self.charset = False
        self.viewport = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "html":
            self.html_lang = bool(attributes.get("lang"))
        if tag == "meta":
            self.charset |= bool(attributes.get("charset"))
            self.viewport |= str(attributes.get("name") or "").lower() == "viewport"
        for name in ("href", "src", "poster"):
            value = attributes.get(name)
            if value:
                self.links.append(value.strip())


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def local_target(source: Path, reference: str) -> Path | None:
    parsed = urlsplit(reference)
    if parsed.scheme or reference.startswith("//") or not parsed.path:
        return None
    path = unquote(parsed.path)
    return (WEB / path.lstrip("/") if path.startswith("/") else source.parent / path).resolve()


def validate() -> int:
    errors: list[str] = []
    pages = sorted(WEB.glob("*.html"))
    course_pages = 0
    storage_pages = {"index.html", "campus.html", "agenda.html", "ingles.html", "traductor.html"}

    for page in pages:
        source = page.read_text(encoding="utf-8")
        parser = HtmlAssets()
        parser.feed(source)
        if not source.lstrip().lower().startswith("<!doctype html>"):
            fail(f"{page.name}: falta HTML5 doctype", errors)
        if not parser.html_lang:
            fail(f"{page.name}: falta el idioma del documento", errors)
        if not parser.charset:
            fail(f"{page.name}: falta la declaración de charset", errors)
        if not parser.viewport:
            fail(f"{page.name}: falta viewport móvil", errors)

        if "src=\"assets/js/course-runtime.js\"" in source:
            course_pages += 1
            if 'href="assets/css/course.css"' not in source:
                fail(f"{page.name}: no carga course.css", errors)
            if source.index('src="assets/js/campus-storage.js"') > source.index("const PAGE="):
                fail(f"{page.name}: el adaptador de almacenamiento carga tarde", errors)
            if source.index("const PAGE=") > source.index('src="assets/js/course-runtime.js"'):
                fail(f"{page.name}: el motor carga antes que los datos", errors)
            storage_pages.add(page.name)

        for reference in parser.links:
            target = local_target(page, reference)
            if target is None:
                continue
            try:
                target.relative_to(ROOT)
            except ValueError:
                fail(f"{page.name}: la ruta sale del proyecto: {reference}", errors)
                continue
            if not target.exists():
                fail(f"{page.name}: no existe el recurso {reference}", errors)
            elif target.is_dir() and not (target / "index.html").exists():
                fail(f"{page.name}: el enlace apunta a una carpeta sin index.html: {reference}", errors)

    if not pages:
        fail("No se encontraron páginas HTML en la raíz", errors)
    if course_pages < 40:
        fail(f"Solo {course_pages} páginas cargan el motor compartido; se esperaban al menos 40", errors)

    for name in sorted(storage_pages):
        page = WEB / name
        if page.exists() and 'src="assets/js/campus-storage.js"' not in page.read_text(encoding="utf-8"):
            fail(f"{name}: no carga campus-storage.js", errors)

    css_path = WEB / "assets" / "css" / "course.css"
    css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""
    for match in re.finditer(r"url\(\s*(['\"]?)([^)'\"\s]+)", css, re.IGNORECASE):
        reference = match.group(2)
        if reference.startswith(("data:", "http:", "https:", "//")):
            continue
        target = (css_path.parent / unquote(reference)).resolve()
        if not target.exists():
            fail(f"course.css: no existe el recurso {reference}", errors)

    course_dir = ROOT / "curriculum" / "code"
    courses = [path for path in course_dir.iterdir() if path.is_dir() and re.match(r"^\d+_", path.name)] if course_dir.exists() else []
    if len(courses) != 46:
        fail(f"Se esperaban 46 carpetas de cursos y se encontraron {len(courses)}", errors)

    apk = ROOT / "android" / "Campus_de_Estudio_Android_v3.apk"
    apk_ok = apk.is_file()
    if not apk_ok:
        fail("Falta android/Campus_de_Estudio_Android_v3.apk", errors)
    else:
        if apk.stat().st_size >= MAX_GITHUB_FILE_SIZE:
            fail("La APK rebasa el límite de tamaño de archivo de GitHub", errors)
            apk_ok = False
        try:
            with zipfile.ZipFile(apk) as archive:
                if "AndroidManifest.xml" not in archive.namelist():
                    fail("La APK no contiene AndroidManifest.xml", errors)
                    apk_ok = False
                corrupt = archive.testzip()
                if corrupt:
                    fail(f"La APK tiene una entrada ZIP dañada: {corrupt}", errors)
                    apk_ok = False
        except (OSError, zipfile.BadZipFile) as error:
            fail(f"La APK no es un paquete ZIP válido: {error}", errors)
            apk_ok = False

    if not (WEB / "assets" / "js" / "campus-storage.js").is_file():
        fail("Falta el adaptador compartido campus-storage.js", errors)
    if "localStorage." in (WEB / "assets" / "js" / "course-runtime.js").read_text(encoding="utf-8"):
        fail("El motor de cursos accede directamente a localStorage", errors)

    # Audios del curso de inglés: ingles.html los pide como "assets/audio/" + archivo.
    english = WEB / "ingles.html"
    audio_refs: set[str] = set()
    if english.is_file():
        audio_refs = set(re.findall(r'"([0-9a-f]{10}\.mp3)"', english.read_text(encoding="utf-8")))
        audio_dir = WEB / "assets" / "audio"
        missing = sorted(name for name in audio_refs if not (audio_dir / name).is_file())
        if missing:
            fail(f"Faltan {len(missing)} audios de inglés en web/assets/audio (p. ej. {missing[0]})", errors)

    print(f"HTML: {len(pages)} páginas; cursos con motor compartido: {course_pages}")
    print(f"Audios de inglés referenciados: {len(audio_refs)}")
    print(f"Cursos fuente: {len(courses)}; APK: {'OK' if apk_ok else 'revisar'}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Validación estática: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
