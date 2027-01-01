# Hourly demand

Estimate hourly demand from operating details, synthetic archetypes and monthly kWh. Scale the weekly shape to the weather index and reconcile each month. Return model metadata and warnings with the profile.

## Code

- [load.py](../../backend/src/gadded/energy/load.py)
- [load_ml.py](../../backend/src/gadded/energy/load_ml.py)
- [resources.py](../../backend/src/gadded/application/resources.py)
- [archetypes.json](../../data/load_archetypes/archetypes.json)
- [Technical.tsx](../../frontend/src/pages/Technical.tsx)

## Tests

Check the deterministic fallback at low confidence and surface reconciliation errors. Synthetic accuracy cannot establish performance on measured factories.

- [test_load.py](../../backend/tests/unit/test_load.py)
- [test_load_ml.py](../../backend/tests/unit/test_load_ml.py)

See the [feature map](README.md) and the [load profile ML](../ai/load-profile-ml.md) guide.

[Context index](../README.md)
