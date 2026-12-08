<p align="center"><b>Español</b> · <a href="README.en.md">English</a></p>

# Campus de Estudio

Plataforma educativa estatica en espanol con 48 cursos interactivos, herramientas de estudio, libros PDF, audio y material fuente de 46 materias. El repositorio incluye un flujo reproducible de analisis descriptivo de la estructura curricular.

## Estructura

```text
web/                       Aplicacion estatica y recursos publicados
  assets/                  CSS, JavaScript compartido, libros, audio y fuentes
curriculum/code/           Material educativo fuente de 46 cursos
data/processed/            Catalogo derivado en CSV y JSON
src/campus_analytics/      Generador reproducible del catalogo
notebooks/                 Exploracion descriptiva del curriculo
reports/                   Informes de calidad e historicos
android/                    APK publicada, sin fuente Android nativa
tests/                      Pruebas existentes y guias de navegador
tools/                      Validador estatico del sitio
docs/                       Indice de documentacion
.github/workflows/          Controles automatizados de calidad
```

El `index.html` de la raiz redirige a `web/` para conservar GitHub Pages publicado desde la raiz de `main`. La entrada de la aplicacion es [`web/index.html`](web/index.html).

## Ejecutar la aplicacion

No necesita instalacion ni backend. Desde la raiz ejecuta `python -m http.server 8000` y abre <http://localhost:8000> o <http://localhost:8000/web/>. La APK esta en [`android/Campus_de_Estudio_Android_v3.apk`](android/Campus_de_Estudio_Android_v3.apk).

## Analitica curricular

El catalogo se deriva de la metadata embebida en las paginas de curso. Incluye identificadores, titulos, procedencia y conteos de bloques, temas, preguntas y ejercicios. No copia respuestas ni lecciones completas; tampoco representa actividad o resultados de estudiantes.

Con Python 3.12 o superior, instala las dependencias opcionales del notebook y genera el catalogo:

```bash
python -m pip install -e ".[analysis]"
python -m campus_analytics.catalog --build
python -m campus_analytics.catalog --check
```

Los archivos derivados se escriben en `data/processed/`. [`data/README.md`](data/README.md) documenta procedencia, campos y limites. [`notebooks/01_curriculum_overview.ipynb`](notebooks/01_curriculum_overview.ipynb) permite explorar el catalogo con pandas y matplotlib.

## Material educativo fuente

Consulta [`curriculum/code/README.md`](curriculum/code/README.md) para el indice de materias y sus requisitos. Algunos ejemplos necesitan interpretes o compiladores especificos. Este material no es el codigo nativo de la APK.

## Documentacion

- [Instalar en iPhone/iPad](docs/INSTALAR_IOS.md): guia de la PWA y sus limites.
- [`ARCHITECTURE.md`](ARCHITECTURE.md): responsabilidades y limites entre componentes.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): convenciones de desarrollo.
- [`docs/README.md`](docs/README.md): indice de documentacion vigente e historica.
- [`reports/README.md`](reports/README.md): informes del proyecto.
- [`tests/README.md`](tests/README.md): comprobaciones existentes y pruebas de navegador.

GitHub Actions ejecuta los controles configurados para el sitio y el material Python. Regenera el catalogo cuando cambie la metadata de los cursos.

## GitHub Pages

**Catálogo en inglés:** [English course catalog](https://dodysalim.github.io/campus-de-estudio/web/catalog.en.html). Los nombres y las descripciones están en inglés; las lecciones y evaluaciones originales permanecen principalmente en español.

Pages conserva la entrada en la raiz y redirige a `web/`. Si Pages esta habilitado para `main` con la carpeta raiz, la URL publicada es <https://dodysalim.github.io/campus-de-estudio/>.

## Calidad de código y seguridad

- [SonarQube Cloud: análisis de la rama main](https://sonarcloud.io/project/overview?id=dodysalim_campus-de-estudio).
- La revisión incluye las lecciones, notebooks y exportaciones. La duplicación intencional entre formatos educativos debe interpretarse por separado del código de aplicación; el análisis automático no mide la cobertura de pruebas.
- Consulta los [archivos fuente actualizados](curriculum/code/) y las páginas web. El ZIP de materiales es una instantánea anterior a las correcciones de diciembre de 2026; aún debe regenerarse.
