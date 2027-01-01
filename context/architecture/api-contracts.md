# HTTP interface

[The application factory](../../backend/src/gadded/main.py) mounts all routes under `/api`. Use the following entry points for exact paths, request fields, status codes and error handling.

| Task | Source of truth | Behavior to preserve |
| --- | --- | --- |
| Check availability | [System routes](../../backend/src/gadded/api/routes/health.py) and [defaults](../../backend/src/gadded/api/routes/assessments.py) | Read public metadata without contacting providers. |
| Manage a session | [Auth routes](../../backend/src/gadded/api/routes/auth.py) and [dependencies](../../backend/src/gadded/api/dependencies.py) | Registration signs in the owner. Logout invalidates the session. |
| Upload or run | [Assessment routes](../../backend/src/gadded/api/routes/assessments.py) and [request models](../../backend/src/gadded/api/schemas.py) | Check ownership before analysis. The optional search flag controls vendor discovery. |
| Reopen or download | [Saved work](../../backend/src/gadded/application/saved_work.py) | Reuse stored results. Foreign and missing records produce the same response. |
| Explain a run | [Explanation service](../../backend/src/gadded/application/explanation.py) | A separate request generates the explanation once. A failure leaves the original run usable. |

For the response structure, follow [run_assessment](../../backend/src/gadded/application/assessment.py) through the assessment route to [assessment_response](../../backend/src/gadded/application/saved_work.py). HTML stays on the server.

When changing the interface, check the [web client](../../frontend/src/lib/api.ts), [TypeScript types](../../frontend/src/data/types.ts) and [integration tests](../../backend/tests/integration/test_saved_work.py).

[Context index](../README.md)
