# Persistence and ownership

[SQLAlchemy models](../../backend/src/gadded/persistence/database.py) define five tables. A user owns sessions, projects and file records. A project groups assessments. Each assessment stores input, payload and a nullable explanation. A file record connects its object key to an owner and, once attached, an assessment.

[Saved work](../../backend/src/gadded/application/saved_work.py) checks ownership before use. Each successful run writes PDF and JSON objects before committing the database records. Uploads begin unattached and can be associated once. Database rollback cannot undo an external object write. Reopening reads the saved payload.

[Storage](../../backend/src/gadded/persistence/storage.py) uses local files or OBS. Direct development defaults to SQLite. Local Compose runs PostgreSQL and a file volume. Production targets RDS and OBS. Startup creates missing tables only. Plan explicit migrations for existing tables. See [security](../rules/security.md).

[Context index](../README.md)
