# Authentication

Sign in with email and password to access private work. Registration starts a seven-day session. The browser holds an HttpOnly cookie and the server stores a token hash.

## Code

- [auth.py](../../backend/src/gadded/api/routes/auth.py)
- [dependencies.py](../../backend/src/gadded/api/dependencies.py)
- [security.py](../../backend/src/gadded/core/security.py)
- [Login.tsx](../../frontend/src/pages/Login.tsx)
- [store.tsx](../../frontend/src/state/store.tsx)

## Tests

Check duplicate registration, expired sessions and logout. Private requests without a valid session must fail.

- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)
- [test_cloud_features.py](../../backend/tests/unit/test_cloud_features.py)

See the [feature map](README.md) and the [security](../rules/security.md) guide.

[Context index](../README.md)
