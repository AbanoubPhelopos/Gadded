# Assessment intake

Start from the golden defaults. Submit the factory, consumption, site, finance and location fields to POST /api/assessments. A successful run returns the saved result and chart data.

## Code

- [Intake.tsx](../../frontend/src/components/assessment/Intake.tsx)
- [store.tsx](../../frontend/src/state/store.tsx)
- [schemas.py](../../backend/src/gadded/api/schemas.py)
- [assessments.py](../../backend/src/gadded/api/routes/assessments.py)
- [assessment.py](../../backend/src/gadded/application/assessment.py)
- [contracts.py](../../backend/src/gadded/contracts.py)
- [golden_case.json](../../data/golden_case.json)

## Tests

Reject blank names, names over 200 characters, roofs above 30,000 square metres and coordinates outside the demo area. Preserve edits on failure and flag earlier results after edits.

- [test_contracts.py](../../backend/tests/unit/test_contracts.py)
- [test_api.py](../../backend/tests/integration/test_api.py)
- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)

See the [feature map](README.md) and the [API contracts](../architecture/api-contracts.md) guide.

[Context index](../README.md)
