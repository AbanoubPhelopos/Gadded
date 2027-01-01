# Finance and risk

Calculate cash or financed scenarios from the selected capacity, annual savings and versioned EGP assumptions. A seeded Monte Carlo simulation returns P10, P50 and P90 estimates, sensitivity drivers and optional target-payback probability.

## Code

- [finance.py](../../backend/src/gadded/economics/finance.py)
- [risk.py](../../backend/src/gadded/economics/risk.py)
- [assessment.py](../../backend/src/gadded/application/assessment.py)
- [assumptions.json](../../data/assumptions.json)
- [Financial.tsx](../../frontend/src/pages/Financial.tsx)

## Tests

Handle undefined IRR and unrecovered payback explicitly. Verify reproducibility and keep the distribution separate from individual scenario values.

- [test_finance.py](../../backend/tests/unit/test_finance.py)
- [test_risk.py](../../backend/tests/unit/test_risk.py)

See the [feature map](README.md) and the [assumptions](../data/assumptions.md) guide.

[Context index](../README.md)
