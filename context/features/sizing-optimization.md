# Capacity selection

The optimizer divides roof area by area per kW and uses the budget to limit the regular candidate grid. It compares project NPV using savings, capital costs and operating costs. The response includes the candidate table and winning capacity.

## Code

- [optimization.py](../../backend/src/gadded/energy/optimization.py)
- [matching.py](../../backend/src/gadded/energy/matching.py)
- [finance.py](../../backend/src/gadded/economics/finance.py)
- [Technical.tsx](../../frontend/src/pages/Technical.tsx)

## Tests

An explicit target currently passes a roof check only and may exceed the budget. Review this edge case before promising a strict cap. Regulatory checks run after sizing.

- [test_optimization.py](../../backend/tests/unit/test_optimization.py)
- [test_matching.py](../../backend/tests/unit/test_matching.py)
- [test_finance.py](../../backend/tests/unit/test_finance.py)

See the [feature map](README.md) and the [backlog](../plans/backlog.md) guide.

[Context index](../README.md)
