from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.core.config import database_path
from app.database.session import make_engine
from app.modules.catalog.service import public_catalog, filter_catalog

ROOT = Path(__file__).parent

def create_app(db_path: Path | None = None):
    engine = make_engine(db_path or database_path())

    @asynccontextmanager
    async def lifespan(_app):
        # Fail closed if migrations have not been applied.
        with engine.connect() as conn:
            conn.execute(text("SELECT id FROM applications LIMIT 1"))
            conn.execute(text("SELECT id FROM categories LIMIT 1"))
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="Home", docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)
    app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
    templates = Jinja2Templates(directory=ROOT / "templates")

    @app.middleware("http")
    async def headers(request, call_next):
        response = await call_next(request)
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.get("/", response_class=HTMLResponse)
    def index(request: Request, q: str = Query("", max_length=200), category: str = Query("", max_length=20)):
        selected = int(category) if category.isascii() and category.isdecimal() else None
        with Session(engine) as session:
            all_items = public_catalog(session)
        groups = list({item["category_id"]: item["category"] for item in all_items}.items())
        items = filter_catalog(all_items, q, selected)
        return templates.TemplateResponse(request=request, name="index.html",
            context={"items": items, "groups": groups, "q": q, "selected": selected})

    @app.get("/healthz")
    def health():
        with engine.connect() as conn:
            conn.execute(text("SELECT id FROM applications LIMIT 1"))
            conn.execute(text("SELECT id FROM categories LIMIT 1"))
        return {"status": "ok"}

    return app

app = create_app()
