# Reports and snapshots

Render the structured result to HTML and convert it to an English PDF for the web run. Store the PDF and JSON snapshot before committing the assessment. The report endpoint returns the stored PDF bytes.

## Code

- [report.py](../../backend/src/gadded/reporting/report.py)
- [pdf.py](../../backend/src/gadded/reporting/pdf.py)
- [saved_work.py](../../backend/src/gadded/application/saved_work.py)
- [storage.py](../../backend/src/gadded/persistence/storage.py)
- [Report.tsx](../../frontend/src/pages/Report.tsx)

## Tests

A storage outage must prevent a completed record with missing files. Check access control and byte stability after reopening. Later explanations do not regenerate reports.

- [test_report.py](../../backend/tests/integration/test_report.py)
- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)

See the [feature map](README.md) and the [database](../architecture/database.md) guide.

[Context index](../README.md)
