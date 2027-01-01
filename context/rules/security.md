# Security and access

Keep provider keys, database credentials and session tokens out of source, browser bundles, notebook outputs, logs and documentation. Use [environment settings](../services/environment.md). Never paste real credentials into examples.

Authenticate private requests. Check ownership on the server for projects, runs and files. Verify input references before analysis. Preserve session expiry, password hashing, cookie protections and private object storage. Serve downloads through the authenticated API.

Use [isolation tests](../../backend/tests/integration/test_saved_work.py) for cross-account access and upload reuse. Use disposable test data. Obtain explicit permission before live spending, provisioning or publishing.

[Context index](../README.md)
