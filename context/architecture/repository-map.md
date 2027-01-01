# Where to start a change

| Responsibility | Entry point | Follow through |
| --- | --- | --- |
| Start or build | [Makefile](../../Makefile) | [Developer guide](../../README.md) |
| Navigation and state | [App](../../frontend/src/App.tsx) | [Store](../../frontend/src/state/store.tsx) and [client](../../frontend/src/lib/api.ts) |
| HTTP and validation | [App factory](../../backend/src/gadded/main.py) | [Routes](../../backend/src/gadded/api/routes/) and [schemas](../../backend/src/gadded/api/schemas.py) |
| Analysis | [Orchestration](../../backend/src/gadded/application/assessment.py) | [Feature map](../features/README.md) and [tests](../../backend/tests/) |
| Cached inputs | [Resource loader](../../backend/src/gadded/application/resources.py) | [Data inventory](../../data/README.md) |
| Save or reopen | [Saved work](../../backend/src/gadded/application/saved_work.py) | [Database and files](database.md) |
| Reproduce the case | [Notebook](../../gadded.ipynb) | [Generated outputs](../../artifacts/README.md) |
| Containers | [Backend image](../../backend/Dockerfile) and [frontend image](../../frontend/Dockerfile) | [Cloud setup](../services/huawei-cloud.md) |

[Context index](../README.md)
