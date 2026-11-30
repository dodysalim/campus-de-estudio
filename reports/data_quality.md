# Calidad del catalogo

## Cobertura actual

El catalogo generado contiene **48 cursos**, extraidos de la metadata `PAGE` declarada en las paginas bajo `web/`.

| Metrica | Total |
|---|---:|
| Cursos | 48 |
| Bloques | 218 |
| Temas | 1269 |
| Preguntas declaradas | 1269 |
| Preguntas con opciones | 1269 |
| Ejercicios | 3064 |

## Controles y limites

- El generador requiere metadata `PAGE` legible y se detiene si no puede interpretarla. Un escape no estandar conocido se normaliza antes de decodificar.
- Los campos numericos cuentan estructura declarada; los cursos pueden organizar el contenido con distinta granularidad.
- La presencia de `q` u `o` se cuenta como pregunta o pregunta con opciones, pero no valida unicidad, correccion o calidad pedagogica.
- Estos datos describen el curriculo publicado, no usuarios, progreso, resultados ni eficacia del aprendizaje.
- `source_path` lleva a la pagina de origen. `html_bytes` ayuda a reconocer cambios de tamano, pero no sustituye el control de versiones.

Regenera con `python -m campus_analytics.catalog --build` y compara con `python -m campus_analytics.catalog --check`.
