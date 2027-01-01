# Huawei Cloud integration

| Target | Local counterpart | Implementation and verification |
| --- | --- | --- |
| ECS | Local Docker host | [Production Compose](../../compose.prod.yaml) serves the web app through [Nginx](../../frontend/nginx.prod.conf). Check HTTPS and the API through the proxy. |
| RDS for PostgreSQL | PostgreSQL 16 in Compose, SQLite in standalone development | [Database](../../backend/src/gadded/persistence/database.py). Confirm an owned run survives sign-out and a new session. |
| OBS | File volume or local directory | [Storage adapter](../../backend/src/gadded/persistence/storage.py). Match private object keys to records and reopen the original PDF. |
| MaaS | Optional service disabled without credentials | [Explanation](../features/ai-explanation.md). Confirm generation and reuse of a bilingual response. |

All four integrations await live verification. Follow the [deployment guide](../../docs/deployment.md) only with authorization. Confirm region, endpoint and model availability before provisioning. Record the date, environment, relevant revision and redacted evidence in [progress](../progress-tracker.md).

[Context index](../README.md)
