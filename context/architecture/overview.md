# Architecture

Two entry points share one Python engine. The [web client](frontend.md) calls FastAPI through a same-origin proxy. The [notebook](../../gadded.ipynb) imports the domain modules directly and shows intermediate results. Only the web path requires sessions and saves assessments for users.

Follow the [pipeline](assessment-pipeline.md) for calculations, the [database guide](database.md) for persistence and the [deployment guide](../../docs/deployment.md) for production. The [architecture diagram](../../docs/architecture.md) includes the historical import map.

Use the [repository map](repository-map.md) to locate code and the [stack](tech-stack.md) to check dependencies before adding one.

[Context index](../README.md)
