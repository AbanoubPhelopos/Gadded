# Domain contracts

[contracts.py](../../backend/src/gadded/contracts.py) defines the canonical Pydantic models. The [golden case](../../data/golden_case.json) demonstrates AssessmentInput. HTTP adds a [request envelope](api-contracts.md). Use the top-level saved assessment and project IDs for subsequent requests. The input's project identifier and the engine's run ID serve different purposes.

- The [factory validator](../../backend/src/gadded/contracts.py) allows a representative monthly reading. The [CSV parser](../../backend/src/gadded/application/consumption_csv.py) requires a full year. Preserve this distinction when changing intake.
- For aligned hourly intervals, self-consumption is the smaller of load and generation. Imports equal positive unmet load. Exports equal positive surplus. One hour at 1 kW yields 1 kWh. Preserve time zones and reconcile monthly totals.
- Follow [assemble_result](../../backend/src/gadded/reporting/report.py) to see how the analytical stages populate AssessmentResult. Preserve missing payback and IRR values as null.
- A RegulatoryFinding links rule IDs to citations. A VendorCandidate carries evidence. Use the [evidence rules](../rules/ai-and-evidence.md) when changing either.

Update [client types](../../frontend/src/data/types.ts), [contract tests](../../backend/tests/unit/test_contracts.py) and [matching tests](../../backend/tests/unit/test_matching.py) where affected.

[Context index](../README.md)
