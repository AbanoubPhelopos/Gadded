# Consumption upload

Upload a UTF-8 CSV of up to 64 KiB with month and kwh columns. The parser accepts a byte order mark and sorts readings from January to December. The API returns the values and a file ID.

## Code

- [Intake.tsx](../../frontend/src/components/assessment/Intake.tsx)
- [api.ts](../../frontend/src/lib/api.ts)
- [consumption_csv.py](../../backend/src/gadded/application/consumption_csv.py)
- [saved_work.py](../../backend/src/gadded/application/saved_work.py)
- [assessments.py](../../backend/src/gadded/api/routes/assessments.py)

## Tests

Reject duplicate or missing months and nonpositive or nonfinite readings. Verify ownership and allow a saved attachment to be used only once.

- [test_cloud_features.py](../../backend/tests/unit/test_cloud_features.py)
- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)

See the [feature map](README.md) and the [database](../architecture/database.md) guide.

[Context index](../README.md)
