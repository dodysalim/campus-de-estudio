# Existing checks

The repository contains Node storage tests, a static site validator, and browser scripts that require Playwright.

## Quick checks

Requirements: Node.js 20 or newer and Python 3.12 or newer. From the repository root:

```bash
npm test
python -m compileall -q curriculum/code
```

`npm test` runs the existing `CampusStorage` unit tests and `tools/validate_site.py`. The validator checks page markup, local links, shared course resources, 46 course source directories, and APK integrity. GitHub Actions runs the configured checks.

## Browser checks

Browser scripts require Playwright and its Chromium installation. Install them in a separate virtual environment as described by the official Playwright Python instructions.

From the repository root, set the application path before running scripts:

PowerShell:

```powershell
$env:CAMPUS_DIR = (Resolve-Path .\web).Path
python tests/04_integridad_datos_preguntas.py
python tests/02_progreso_movil_dependencias.py
python tests/03_simulacro_ug.py
python tests/05_ingles_audio.py
python tests/06_indice_busqueda_navegacion.py
python tests/01_cursos_temas_lecciones_quiz.py web tests/reporte_cursos.json
```

macOS or Linux: set `CAMPUS_DIR` to `$(pwd)/web` and run the same Python commands.
