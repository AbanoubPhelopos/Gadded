# Gadded backend

Install from the repository root with `python -m pip install -e './backend[dev,notebook]'`.
Start the API with `python -m uvicorn gadded.main:app --reload`.
Run tests with `python -m pytest -c backend/pyproject.toml backend/tests`.

## Responsibilities

| Package | Owns |
| --- | --- |
| `api/` | HTTP routes and request envelopes |
| `application/` | Assessment orchestration, saved work, CSV reading, AI explanation, feasibility |
| `core/` | Settings, password and session handling, shared disclosures |
| `contracts.py` | Canonical Pydantic domain models |
| `energy/` | Load estimation/ML, PV physics, hourly matching, capacity optimization |
| `economics/` | Financial formulas and seeded Monte Carlo risk |
| `siting/` | Source-aware GIS screening |
| `persistence/` | Database tables and file storage (OBS, or a local folder in development) |
| `regulatory/` | Evidence retrieval and deterministic rules |
| `discovery/` | Evidence-gated EPC company search |
| `integrations/` | Weather I/O and shared provider adapters |
| `reporting/` | Result assembly, HTML report, and PDF conversion |

HTTP routes delegate to application code. Domain calculations never import HTTP code.
The frontend and notebook use the same package; no second calculation implementation exists.

`requirements/runtime.txt` is the runtime dependency source read by `pyproject.toml`.
The `dev` and `notebook` extras isolate optional tools. PDF reports need the Pango system library.

Data defaults to the checkout's root `data/`, independent of the working directory.
Set `GADDED_DATA_DIR` explicitly for installed/container deployments. Generated files
use `GADDED_ARTIFACT_DIR` (default `artifacts/`). Pure calculations receive their inputs
directly; settings are used only at I/O boundaries.

Without `DATABASE_URL` the API uses SQLite at `artifacts/gadded.db`; without `OBS_BUCKET`
it stores files in `artifacts/storage/`. Set `GADDED_TEST_DATABASE_URL` to run the saved-work
tests against an empty PostgreSQL database.

Tests are split into `tests/unit/` and `tests/integration/`. Provider tests skip without
keys. Keep keys unset for offline validation.
