"""Request-scoped database session, storage, and signed-in user."""
from datetime import UTC, datetime
from typing import Annotated

from fastapi import Cookie, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from gadded.core.security import hash_token
from gadded.persistence.database import LoginSession, User, get_session
from gadded.persistence.storage import Storage, get_storage

SESSION_COOKIE = "gadded_session"

Database = Annotated[Session, Depends(get_session)]
Files = Annotated[Storage, Depends(get_storage)]


def current_user(db: Database, gadded_session: Annotated[str | None, Cookie()] = None) -> User:
    if gadded_session:
        user = db.scalar(select(User).join(LoginSession).where(
            LoginSession.token_hash == hash_token(gadded_session),
            LoginSession.expires_at > datetime.now(UTC),
        ))
        if user:
            return user
    raise HTTPException(401, "Please sign in.")


CurrentUser = Annotated[User, Depends(current_user)]
