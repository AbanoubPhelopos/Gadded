"""FastAPI composition root. Run with ``uvicorn gadded.main:app``."""
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from gadded.api.routes import assessments, auth, health
from gadded.application.saved_work import NotFound
from gadded.persistence.database import create_tables
from gadded.persistence.storage import StorageError

logger = logging.getLogger(__name__)


@asynccontextmanager
async def _lifespan(_app: FastAPI) -> AsyncIterator[None]:
    create_tables()
    yield


def create_app() -> FastAPI:
    """Compose HTTP routers without initializing models or calling AI providers."""
    application = FastAPI(title="Gadded Assessment API", version="0.3.0", lifespan=_lifespan)
    for module in (health, auth, assessments):
        application.include_router(module.router, prefix="/api")

    @application.exception_handler(NotFound)
    def not_found(_request: Request, exc: NotFound) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, 404)

    @application.exception_handler(StorageError)
    def storage_failed(_request: Request, exc: StorageError) -> JSONResponse:
        logger.error("Storage failure: %s", exc)
        return JSONResponse({"detail": "File storage is unavailable. Please retry."}, 503)

    return application


app = create_app()
