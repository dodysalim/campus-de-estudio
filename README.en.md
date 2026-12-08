<h1 align="center">Campus de Estudio · Study Campus</h1>
<p align="center"><b>Education · Static web · Curriculum analytics</b></p>
<p align="center"><a href="README.md">Español</a></p>

---

Spanish-language static educational platform with 48 interactive courses, study tools, PDF books, audio and source materials for 46 subjects. The repository also includes reproducible descriptive curriculum analytics.

[Open the campus](https://dodysalim.github.io/campus-de-estudio/) · [Web entry point](web/index.html) · [English course catalog](https://dodysalim.github.io/campus-de-estudio/web/catalog.en.html)

The English catalog contains translated course names and descriptions; original lessons, quizzes and progress interfaces remain primarily in Spanish.

## Architecture

| Directory | Purpose |
| --- | --- |
| `web/` | Static application, assets and course pages |
| `curriculum/code/` | Source learning material |
| `data/processed/` | Generated CSV and JSON catalogs |
| `src/campus_analytics/` | Reproducible catalog generator |
| `notebooks/` | Descriptive curriculum analysis |
| `reports/`, `docs/`, `tests/`, `tools/` | Documentation and validation |
| `android/` | Published APK; no native source code |

## Run locally

```bash
python -m http.server 8000
```

Open http://localhost:8000/web/. No backend is required. The root `index.html` redirects to `web/` and supports GitHub Pages deployment. The Android package is in [android/](android/).

## Curriculum analytics

With Python 3.12+, run:

```bash
python -m pip install -e ".[analysis]"
python -m campus_analytics.catalog --build
python -m campus_analytics.catalog --check
```

The catalog uses course metadata and counts of topics, exercises and questions. It does not contain student activity or learning outcomes. Explore [the overview notebook](notebooks/01_curriculum_overview.ipynb) and [data documentation](data/README.md).

## Documentation

- [Architecture](ARCHITECTURE.md), [Contributing](CONTRIBUTING.md), [documentation index](docs/README.md)
- [Learning material](curriculum/code/README.md), [quality reports](reports/README.md), [tests](tests/README.md)
- [iOS installation (Spanish)](docs/INSTALAR_IOS.md)

GitHub Actions runs configured checks. Course content remains primarily Spanish; this English guide does not imply all lessons are translated.

## Code quality and security

- [SonarQube Cloud: main branch analysis](https://sonarcloud.io/project/overview?id=dodysalim_campus-de-estudio).
- The scan includes lessons, notebooks and exports. Intentional duplication across educational formats should be interpreted separately from application code; automatic analysis does not measure test coverage.
- See the [updated source materials](curriculum/code/) and the web lessons. The educational ZIP is a snapshot predating the December 2026 corrections; it still needs to be regenerated.
