# Reference inputs

[Inventory](../../data/README.md) lists shared files. [Resources](../../backend/src/gadded/application/resources.py) loads the cached data and model used by the web engine.

- Reproduce the [golden case](../../data/golden_case.json) with the committed [weather CSV](../../data/weather_10ramadan_cached.csv). Its [metadata](../../data/weather_10ramadan_cached.meta.json) records UTC input, Cairo display time, retrieval date and station coordinates. The API uses its own demo boundary.
- [Load archetypes](../../data/load_archetypes/archetypes.json) represent synthetic factory patterns. [GIS layers](../../data/zones.geojson) include a synthetic protected-area example.
- [Regulatory excerpts](../../data/regulations/excerpts.json) include research summaries. [Rules](../../data/regulations/rules.json) reference excerpt IDs directly.

Follow the [source review process](research-and-sources.md) when replacing data. Keep generated outputs under [artifacts](../../artifacts/README.md).

[Context index](../README.md)
