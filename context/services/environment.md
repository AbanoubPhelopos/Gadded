# Configuration reference

Start with [the example](../../.env.example). Check [local Compose](../../compose.yaml) and [production Compose](../../compose.prod.yaml) to see which variables reach containers. Restart after changing cached settings.

| Variables | Purpose |
| --- | --- |
| GADDED_DATA_DIR, GADDED_ARTIFACT_DIR | Override reference input and generated output paths. |
| GADDED_PORT, GADDED_TEST_URL | Local web port and the render test target. Default to port 8080 locally. |
| DATABASE_URL, GADDED_COOKIE_SECURE | SQLAlchemy connection and HTTPS cookie behavior. Production sets secure cookies. |
| OBS_BUCKET, OBS_ENDPOINT, OBS_ACCESS_KEY_ID, OBS_SECRET_ACCESS_KEY | Configure private object storage. An unset bucket selects local storage. |
| CERT_DIR | Production certificate directory mounted by Nginx. |
| MAAS_API_KEY, MAAS_BASE_URL, MAAS_MODEL | Enable explanation and override client defaults. |
| GROQ_API_KEY, GEMINI_API_KEY | Enable vendor discovery. |
| GROQ_SEARCH_MODEL, GEMINI_REASONING_MODEL | Model overrides passed by local Compose. Check production forwarding before relying on overrides. |
| GADDED_TEST_DATABASE_URL | Optional disposable test database. [Fixtures](../../backend/tests/conftest.py) drop tables. Never point this at user data. |

Keep values out of documentation and logs. See [security rules](../rules/security.md).

[Context index](../README.md)
