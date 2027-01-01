"""Simple email and password login with a server-side session cookie."""
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Cookie, HTTPException, Response
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from gadded.api.dependencies import SESSION_COOKIE, CurrentUser, Database
from gadded.api.schemas import Credentials
from gadded.core.config import get_settings
from gadded.core.security import hash_password, hash_token, new_token, verify_password
from gadded.persistence.database import LoginSession, User

router = APIRouter(prefix="/auth", tags=["auth"])
SESSION_DAYS = 7
_UNKNOWN_USER_HASH = hash_password("no such user")  # keeps response time similar


def _sign_in(db: Database, response: Response, user: User) -> dict:
    now = datetime.now(UTC)
    token = new_token()
    db.execute(delete(LoginSession).where(LoginSession.expires_at <= now))
    db.add(LoginSession(token_hash=hash_token(token), user_id=user.id,
                        expires_at=now + timedelta(days=SESSION_DAYS)))
    db.commit()
    response.set_cookie(
        SESSION_COOKIE, token, max_age=SESSION_DAYS * 86400, httponly=True, samesite="lax",
        secure=get_settings().cookie_secure,
    )
    return {"email": user.email}


@router.post("/register", status_code=201)
def register(credentials: Credentials, response: Response, db: Database) -> dict:
    user = User(email=credentials.email, password_hash=hash_password(credentials.password))
    db.add(user)
    try:
        db.flush()
    except IntegrityError as exc:
        raise HTTPException(409, "An account with this email already exists.") from exc
    return _sign_in(db, response, user)


@router.post("/login")
def login(credentials: Credentials, response: Response, db: Database) -> dict:
    user = db.scalar(select(User).where(User.email == credentials.email))
    valid = verify_password(credentials.password, user.password_hash if user else _UNKNOWN_USER_HASH)
    if user is None or not valid:
        raise HTTPException(401, "Email or password is incorrect.")
    return _sign_in(db, response, user)


@router.post("/logout", status_code=204)
def logout(
    response: Response, db: Database, gadded_session: Annotated[str | None, Cookie()] = None,
) -> None:
    if gadded_session:
        db.execute(delete(LoginSession).where(LoginSession.token_hash == hash_token(gadded_session)))
        db.commit()
    response.delete_cookie(SESSION_COOKIE)


@router.get("/me")
def me(user: CurrentUser) -> dict:
    return {"email": user.email}
