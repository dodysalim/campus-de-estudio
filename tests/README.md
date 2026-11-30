# Pruebas del Campus

Estos seis scripts conservan las comprobaciones automatizadas del proyecto. Las pruebas de interfaz usan Playwright con Chromium y recorren los cursos desde un servidor local o desde el sistema de archivos.

## Preparación

Las pruebas de almacenamiento y validación estática no requieren paquetes de Node externos: usa `npm test` con Node.js 20 o superior y Python 3.12 o superior.

Desde la raíz del repositorio:

```bash
python -m pip install playwright
python -m playwright install chromium
```

## Ejecutar

En Windows PowerShell:

```powershell
$env:CAMPUS_DIR = (Resolve-Path .).Path
python tests/02_progreso_movil_dependencias.py
python tests/03_simulacro_ug.py
python tests/04_integridad_datos_preguntas.py
python tests/05_ingles_audio.py
python tests/06_indice_busqueda_navegacion.py
```

La primera prueba acepta el directorio web y un archivo de salida como argumentos:

```powershell
python tests/01_cursos_temas_lecciones_quiz.py . tests/reporte_cursos.json
```

La prueba 05 usa recursos de audio locales y Chromium. Algunas comprobaciones de micrófono o síntesis de voz también dependen de los permisos del navegador y del sistema operativo.
