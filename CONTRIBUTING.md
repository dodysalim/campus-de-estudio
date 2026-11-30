# Contributing

The application is a static site in `web/`. Keep page-to-page and asset links relative so the site works under GitHub Pages at `/campus-de-estudio/web/` and with a local server. The root `index.html` redirects to the application.

## Local workflow

From the repository root, run `python -m http.server 8000` and open <http://localhost:8000/web/>. The static app does not require a build step or a backend.

Existing quick checks are documented in [`tests/README.md`](tests/README.md). The GitHub Actions workflow runs them on pushes and pull requests.

## Change the site

- The application home page is `web/index.html`; the root `index.html` is the Pages redirect.
- Course pages live in `web/`. Keep the data declaration before `web/assets/js/course-runtime.js`.
- Shared course behavior lives in `web/assets/js/course-runtime.js`; storage calls go through `web/assets/js/campus-storage.js`; common styles live in `web/assets/css/course.css`.
- Place books, audio, and fonts in their corresponding `web/assets/` subfolders and update references when adding resources.
- User progress is local to the browser. Do not add credentials or sensitive user information.

## Add or update a course

Follow an existing course page and preserve the `PAGE` fields expected by the runtime. Add source material under `curriculum/code/` when applicable. Update the source index and ZIP if the educational bundle changes. There is no page compiler; course pages are maintained as static files.

## Update the analysis data

Course pages are the source for the descriptive catalog. After changing `PAGE` metadata, run:

```bash
python -m pip install -e .
python -m campus_analytics.catalog --build
python -m campus_analytics.catalog --check
```

Review the CSV, JSON, and data-quality summary. Do not describe curriculum counts as student or learning data.
