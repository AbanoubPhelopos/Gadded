# Feasibility status

Resolve findings in order. Insufficient regulatory information, unknown core coverage or unknown ownership takes priority. Next check inapplicability, critical findings, then review conditions or material warnings. Otherwise return likely_feasible. Include reasons.

## Code

- [feasibility.py](../../backend/src/gadded/application/feasibility.py)
- [assessment.py](../../backend/src/gadded/application/assessment.py)
- [Overview.tsx](../../frontend/src/pages/Overview.tsx)

## Tests

Test conflicting signals and precedence. Financial returns, vendor availability, standing disclosures and generated prose must never determine the verdict.

- [test_feasibility.py](../../backend/tests/unit/test_feasibility.py)
- [test_api.py](../../backend/tests/integration/test_api.py)

See the [feature map](README.md) and the [assessment pipeline](../architecture/assessment-pipeline.md) guide.

[Context index](../README.md)
