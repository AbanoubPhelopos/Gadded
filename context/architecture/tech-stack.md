# Technology stack

| Area | Current choices | Source |
| --- | --- | --- |
| Server | Python 3.12+, FastAPI, Uvicorn, Pydantic | [Packaging](../../backend/pyproject.toml) |
| Analytics | NumPy, pandas, pvlib, scikit-learn, numpy-financial, Shapely | [Runtime dependencies](../../backend/requirements/runtime.txt) |
| Storage | SQLAlchemy, psycopg, PostgreSQL, SQLite, OBS SDK | [Persistence](database.md) |
| Web | Node 22.12+, React 19, React Router 7, strict TypeScript, Vite 7, Tailwind 4, Recharts, Lucide | [Manifest](../../frontend/package.json) |
| Reporting | Jinja2, WeasyPrint and Pango for API reports, Matplotlib for the notebook | [Reports](../features/reports.md) |
| Delivery | Docker Compose, Nginx, Make | [Local](../../compose.yaml) and [production](../../compose.prod.yaml) |
| Validation | pytest, notebook execution, TypeScript compilation and React server rendering | [Testing](../rules/testing.md) |

The manifests define dependency ranges. Check the [frontend lockfile](../../frontend/package-lock.json) for resolved versions. See [services](../services/README.md) for provider choices.

[Context index](../README.md)
