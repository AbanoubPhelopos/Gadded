# Site screening

Screen longitude and latitude against local GeoJSON. Return source-labelled findings with severity, method and limitations. Pass relevant finding codes to the regulatory engine.

## Code

- [gis.py](../../backend/src/gadded/siting/gis.py)
- [zones.geojson](../../data/zones.geojson)
- [Site.tsx](../../frontend/src/pages/Site.tsx)
- [feasibility.py](../../backend/src/gadded/application/feasibility.py)

## Tests

Unknown core coverage can block a positive verdict. Preserve synthetic scenario labels. A missing infrastructure record cannot establish clearance.

- [test_gis.py](../../backend/tests/unit/test_gis.py)
- [test_feasibility.py](../../backend/tests/unit/test_feasibility.py)

See the [feature map](README.md) and the [datasets](../data/datasets.md) guide.

[Context index](../README.md)
