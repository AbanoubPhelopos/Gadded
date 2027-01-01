# Assumptions and units

[assumptions.json](../../data/assumptions.json) carries a set ID, version and effective date. Each value has a unit, classification, source and explanatory notes. [AssumptionSet](../../backend/src/gadded/contracts.py) supplies values to calculations.

Trace area per kW and PV losses to [sizing](../features/sizing-optimization.md). Trace tariffs, export treatment, capital cost, operating costs, financing terms and simulation settings to [finance](../features/finance-and-risk.md).

For each change, verify the source, classify the value, update the set version and date, then compare the golden result and sensitivity ranges. Explain material changes. Retain the original inputs and assumptions of saved runs.

[Context index](../README.md)
