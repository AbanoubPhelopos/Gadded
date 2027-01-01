# Python and notebook conventions

Follow [backend boundaries](../architecture/backend.md). Use Python 3.12+, explicit type hints, domain names and docstrings for public interfaces. Keep runtime dependencies in [runtime.txt](../../backend/requirements/runtime.txt) and development tools in [extras](../../backend/pyproject.toml).

Keep calculations pure. Validate contracts at boundaries, preserve units in names and check time zones, duplicates, gaps and 8,760 or 8,784 hourly rows before matching. Preserve financial precision and round at output boundaries. Use versioned assumptions and fixed seeds for reproducibility.

The [notebook](../../gadded.ipynb) calls modules and explains their outputs. Keep it runnable from a clean kernel without secrets or manual edits. Keep outputs compact and avoid overwriting the committed notebook during tests. Use Ruff and [pytest](testing.md) for Python changes.

[Context index](../README.md)
