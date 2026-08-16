from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session
import redis
import secrets
import string

from .database import Base, SessionLocal, engine, get_db
from .models import URL
from .redis_client import get_redis


Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Shortener")


class URLRequest(BaseModel):
    url: HttpUrl


class URLResponse(BaseModel):
    short_code: str
    original_url: str


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "url-shortener",
    }


@app.post("/shorten", response_model=URLResponse)
def shorten_url(
    request: URLRequest,
    db: Session = Depends(get_db),
):
    short_code = generate_short_code()

    while db.query(URL).filter(URL.short_code == short_code).first():
        short_code = generate_short_code()

    new_url = URL(
        short_code=short_code,
        original_url=str(request.url),
        is_active=True,
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    redis_client = get_redis()

    redis_client.set(
        short_code,
        new_url.original_url,
    )

    return {
        "short_code": new_url.short_code,
        "original_url": new_url.original_url,
    }


@app.get("/{short_code}")
def redirect_url(
    short_code: str,
    db: Session = Depends(get_db),
):
    redis_client = get_redis()

    # Check Redis first
    cached_url = redis_client.get(short_code)

    if cached_url:
        return RedirectResponse(url=cached_url)

    # Redis miss → check MySQL
    url = (
        db.query(URL)
        .filter(
            URL.short_code == short_code,
            URL.is_active == True,
        )
        .first()
    )

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found",
        )

    # Store result in Redis
    redis_client.set(
        short_code,
        url.original_url,
    )

    return RedirectResponse(url=url.original_url)
