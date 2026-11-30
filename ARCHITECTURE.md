# Architecture

## System map

```text
web/index.html and course pages
  -> shared JavaScript adapters
  -> browser localStorage for user progress

web course metadata (PAGE)
  -> src/campus_analytics/catalog.py
  -> data/processed/course_catalog.csv and .json
  -> notebooks/ and reports/

curriculum/code/ is separate educational source material.
android/ contains a distributable APK only.
```

## Web application

- `web/*.html` contains the home page, tools, and course pages. Pages remain together because they link to one another using relative URLs.
- `web/assets/js/course-runtime.js` owns common course navigation, search, exercises, and progress integration.
- `web/assets/js/campus-storage.js` isolates JSON reads and writes to browser storage and handles unavailable storage.
- `web/assets/css/course.css` holds shared course styles and local KaTeX font references.
- `index.html` at the repository root redirects to `web/`, preserving the current GitHub Pages root publishing setup.

The course runtime is a shared service for pages; the storage adapter is its persistence boundary. Pages declare content and load storage before the runtime. Keep course metadata separate from behavior, and keep browser persistence behind the adapter.

## Curriculum analytics

`src/campus_analytics/catalog.py` reads the `PAGE` object embedded in each course page and emits aggregate metadata. It uses the Python standard library, sorts records deterministically, and supports `--build` and `--check`. The optional `analysis` dependencies support the notebook only.

The catalog has one record per page. It contains counts and provenance, not full question text, answers, student records, or learning outcomes. `data/README.md` documents fields and limits.

## Design principles

- Single responsibility: browser storage, course rendering, content, and catalog extraction have separate owners.
- Open for extension: a new course can declare data without copying shared runtime behavior.
- Substitutability: course pages follow the data contract consumed by the runtime.
- Interface segregation: the browser storage adapter exposes small read, write, and delete operations.
- Dependency inversion: the runtime calls the storage interface rather than browser storage directly.

These principles describe the current static design; they do not claim a full native Android source project or a server backend.

## Deploy and package boundaries

GitHub Pages serves the repository root. Its redirect sends users to `web/`; application assets remain below that directory. The Android folder contains only the built APK and cannot be rebuilt from this repository. The curriculum examples are independent of both the web runtime and the APK.
