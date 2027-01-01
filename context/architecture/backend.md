# Backend boundaries

[FastAPI](../../backend/src/gadded/main.py) mounts the routers and maps shared exceptions. [Dependencies](../../backend/src/gadded/api/dependencies.py) provide the session owner, database and storage. HTTP validation belongs in [schemas and routes](api-contracts.md).

[Application services](../../backend/src/gadded/application/) coordinate resources, calculations and persistence. The [Python package guide](../../backend/README.md) lists domain responsibilities. Keep network calls, model loading, storage and report rendering outside numerical functions.

Use [settings](../../backend/src/gadded/core/config.py) for paths, [domain contracts](data-contracts.md) for exchanged values and [backend rules](../rules/backend.md) for changes.

[Context index](../README.md)
