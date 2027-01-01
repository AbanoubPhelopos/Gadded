# Saved projects and comparison

Each completed web assessment creates a run. An owned project ID appends it to that project. The projects view compares two summaries by capacity, generation, savings, NPV and median payback. Reopen a run to inspect its full response.

## Code

- [saved_work.py](../../backend/src/gadded/application/saved_work.py)
- [database.py](../../backend/src/gadded/persistence/database.py)
- [Projects.tsx](../../frontend/src/pages/Projects.tsx)
- [store.tsx](../../frontend/src/state/store.tsx)

## Tests

A foreign or missing record returns 404. Verify that reruns preserve earlier snapshots and that comparison handles missing payback.

- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)

See the [feature map](README.md) and the [database](../architecture/database.md) guide.

[Context index](../README.md)
