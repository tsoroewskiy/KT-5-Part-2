from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from starlette.middleware.sessions import SessionMiddleware

from app.database import engine, get_db
from app.models import Base, Post
from app.auth import get_optional_user
from app.routers import auth as auth_router
from app.routers import posts as posts_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog")


app.add_middleware(SessionMiddleware, secret_key="super-secret-key-change-in-production")

templates = Jinja2Templates(directory="app/templates")


app.include_router(auth_router.router)
app.include_router(posts_router.router)


@app.get("/")
async def index(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(get_optional_user),
):
    posts = (
        db.query(Post)
        .order_by(Post.created_at.desc())
        .all()
    )
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "posts": posts, "current_user": current_user},
    )
