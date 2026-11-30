# Datos

`processed/course_catalog.csv` y `.json` se derivan de la metadata embebida en `web/*.html`. Cada fila representa un curso e incluye conteos de bloques, temas, preguntas y ejercicios, indicadores y el tamano de la pagina fuente. No se copian respuestas ni textos completos de lecciones.

## Reproducir

Desde la raiz del repositorio y con Python 3.12 o superior:

```bash
python -m pip install -e .
python -m campus_analytics.catalog --build
python -m campus_analytics.catalog --check
```

El generador usa la biblioteca estandar de Python. El orden de filas y columnas es determinista. Una pagina legado tiene un escape JavaScript que no cumple JSON; el lector normaliza solo las barras que no inician escapes JSON validos antes de decodificar.

## Diccionario y limites

- `course_id`, `title`, `source_path`: identidad y ubicacion de la fuente.
- `blocks`, `topics`, `questions`, `multiple_choice_questions`, `exercises`: conteos estructurales de campos declarados en `PAGE`.
- `exam`, `exam_only`: indicadores booleanos de la pagina.
- `html_bytes`: tamano de la pagina en bytes.

El catalogo describe la estructura publicada del curriculo. No mide aprendizaje, calidad pedagogica, actividad ni rendimiento de estudiantes. Los conteos dependen de los campos declarados y no garantizan que la granularidad sea comparable entre cursos. Regenera los archivos cuando cambie la metadata.
