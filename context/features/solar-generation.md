# Solar generation and energy balance

Use cached weather and versioned tilt, orientation and loss assumptions to generate a unit PV profile with pvlib. Scale by candidate capacity, then match generation to hourly demand for the technical charts.

## Code

- [weather.py](../../backend/src/gadded/integrations/weather.py)
- [pv.py](../../backend/src/gadded/energy/pv.py)
- [matching.py](../../backend/src/gadded/energy/matching.py)
- [EnergyCharts.tsx](../../frontend/src/components/charts/EnergyCharts.tsx)
- [Technical.tsx](../../frontend/src/pages/Technical.tsx)

## Tests

Check aligned timestamps and energy balance. Surplus energy and the value credited for exports depend on distinct calculations. Keep the weather coverage warning visible.

- [test_weather.py](../../backend/tests/unit/test_weather.py)
- [test_pv.py](../../backend/tests/unit/test_pv.py)
- [test_matching.py](../../backend/tests/unit/test_matching.py)

See the [feature map](README.md) and the [data contracts](../architecture/data-contracts.md) guide.

[Context index](../README.md)
