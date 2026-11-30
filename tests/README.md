# Pruebas

El repositorio tiene comprobaciones rápidas que no requieren Playwright y seis scripts de pruebas de navegador más amplias.

## Comprobaciones rápidas

Requisitos: Node.js 20 o superior y Python 3.12 o superior. Desde la raíz del repositorio:

```bash
npm test
python -m compileall -q Campus_Codigo
```

`npm test` ejecuta cinco pruebas unitarias de `CampusStorage` y `tools/validate_site.py`. El validador revisa la estructura HTML, rutas locales, archivos enlazados, los 46 directorios de cursos fuente y la integridad del APK. `compileall` comprueba la sintaxis de los archivos Python sin ejecutar los ejemplos.

GitHub Actions repite estas comprobaciones en los cambios a `main` y en las solicitudes de cambio.

## Preparar las pruebas de navegador

Requieren Python, Playwright y el navegador Chromium que administra Playwright. Para no mezclar estas dependencias con las de los cursos, crea un entorno separado desde la raíz del repositorio.

**Windows PowerShell:**

```powershell
py -m venv .venv-tests
\.venv-tests\Scripts\Activate.ps1
python -m pip install playwright
python -m playwright install chromium
```

**macOS o Linux:**

```bash
python3 -m venv .venv-tests
source .venv-tests/bin/activate
python -m pip install playwright
python -m playwright install chromium
```

## Ejecutar en Windows PowerShell

Desde la raíz del repositorio:

```powershell
$env:CAMPUS_DIR = (Resolve-Path .).Path
python tests/04_integridad_datos_preguntas.py
python tests/02_progreso_movil_dependencias.py
python tests/03_simulacro_ug.py
python tests/05_ingles_audio.py
python tests/06_indice_busqueda_navegacion.py
python tests/01_cursos_temas_lecciones_quiz.py . tests/reporte_cursos.json
```

## Ejecutar en macOS o Linux

Desde la raíz del repositorio:

```bash
export CAMPUS_DIR="$(pwd)"
python tests/04_integridad_datos_preguntas.py
python tests/02_progreso_movil_dependencias.py
python tests/03_simulacro_ug.py
python tests/05_ingles_audio.py
python tests/06_indice_busqueda_navegacion.py
python tests/01_cursos_temas_lecciones_quiz.py . tests/reporte_cursos.json
```

## Qué cubren

| Script | Comprobación principal |
|---|---|
| `01_cursos_temas_lecciones_quiz.py` | Recorre las páginas de curso, temas, preguntas de práctica y lecciones interactivas. Puede tardar más que las demás pruebas. |
| `02_progreso_movil_dependencias.py` | Guarda y recupera progreso, revisa la portada y comprueba anchos de pantalla móviles seleccionados. |
| `03_simulacro_ug.py` | Recorre el flujo del simulacro, el temporizador, la nota y el resumen por bloque. |
| `04_integridad_datos_preguntas.py` | Valida estructura y campos de los bancos de preguntas. Escribe `informe_datos.json` en la carpeta actual; ese informe está excluido de Git. |
| `05_ingles_audio.py` | Revisa referencias a audio y carga un recurso de audio local. No evalúa la calidad auditiva de todas las grabaciones. |
| `06_indice_busqueda_navegacion.py` | Comprueba tarjetas, búsqueda y navegación dentro de cursos seleccionados. |

Los scripts abren archivos locales con `file://`. El permiso de micrófono, las voces instaladas y algunos servicios de traducción dependen del sistema operativo, del navegador y de la conexión. Un resultado correcto aquí no sustituye una prueba en un teléfono Android real.

Las pruebas 01–06 usan Playwright. Las pruebas unitarias de almacenamiento, el validador y la compilación Python son comprobaciones separadas y se pueden ejecutar sin Playwright.
