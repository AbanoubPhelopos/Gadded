"""Isolated storage and database for API tests; nothing touches the developer's data."""
import os

import pytest

from gadded.core.config import get_settings


@pytest.fixture(scope="module")
def app_client(tmp_path_factory):
    """Return a factory of signed-in clients. Set GADDED_TEST_DATABASE_URL to use PostgreSQL."""
    from fastapi.testclient import TestClient

    from gadded.main import app
    from gadded.persistence import database, storage

    folder = tmp_path_factory.mktemp("app")
    caches = (get_settings, database.get_engine, storage.get_storage)
    patch = pytest.MonkeyPatch()
    patch.setenv("GADDED_ARTIFACT_DIR", str(folder))
    patch.setenv(
        "DATABASE_URL", os.getenv("GADDED_TEST_DATABASE_URL") or f"sqlite:///{folder / 'test.db'}",
    )
    for name in ("OBS_BUCKET", "MAAS_API_KEY", "GADDED_COOKIE_SECURE"):
        patch.delenv(name, raising=False)
    for cache in caches:
        cache.cache_clear()
    database.Base.metadata.drop_all(database.get_engine())
    database.create_tables()

    def signed_in(email: str | None = None) -> TestClient:
        client = TestClient(app)
        if email:
            response = client.post("/api/auth/register", json={"email": email, "password": "correct horse"})
            assert response.status_code == 201, response.text
        return client

    yield signed_in
    database.get_engine().dispose()
    patch.undo()
    for cache in caches:
        cache.cache_clear()
