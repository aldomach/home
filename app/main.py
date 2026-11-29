from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Request, Query, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import text, delete
from sqlalchemy.orm import Session
from app.core.config import database_path
from app.database.session import make_engine
from app.modules.catalog.service import public_catalog, filter_catalog

from app.database.models import LoginSession
from app.modules.auth import service as auth
import os

ROOT = Path(__file__).parent

def create_app(db_path: Path | None = None, *, secure_cookies: bool | None = None):
    secure = (os.environ.get('HOME_INSECURE_LOCAL_COOKIES') != '1') if secure_cookies is None else secure_cookies
    engine = make_engine(db_path or database_path())

    @asynccontextmanager
    async def lifespan(_app):
        # Fail closed if migrations have not been applied.
        with engine.connect() as conn:
            conn.execute(text("SELECT id FROM applications LIMIT 1"))
            conn.execute(text("SELECT id FROM categories LIMIT 1"))
            conn.execute(text("SELECT id FROM users LIMIT 1"))
            conn.execute(text("SELECT token_hash FROM login_sessions LIMIT 1"))
            conn.execute(text("SELECT id FROM login_attempts LIMIT 1"))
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
            user, login = auth.current(session, request.cookies.get(auth.COOKIE))
            role = user.role if user else None
            csrf = login.csrf_token if login else None
            all_items = public_catalog(session, role)
        groups = list({item["category_id"]: item["category"] for item in all_items}.items())
        items = filter_catalog(all_items, q, selected)
        return templates.TemplateResponse(request=request, name="index.html",
            context={"items": items, "groups": groups, "q": q, "selected": selected, "role": role, "csrf": csrf})

    def login_page(request, error=None, status=200):
        token = auth.random_token()
        response = templates.TemplateResponse(request=request, name="login.html",
            context={"csrf": token, "error": error}, status_code=status)
        response.set_cookie(auth.LOGIN_CSRF, token, max_age=600, secure=secure,
                            httponly=True, samesite="strict", path="/login")
        return response

    @app.get("/login", response_class=HTMLResponse)
    def login_get(request: Request):
        return login_page(request)

    @app.post("/login")
    def login_post(request: Request, username: str = Form(..., max_length=80),
                   password: str = Form(..., max_length=256), csrf: str = Form(..., max_length=128)):
        if not auth.same(csrf, request.cookies.get(auth.LOGIN_CSRF)):
            raise HTTPException(403, "Solicitud no válida")
        name = username.strip().casefold()
        peer = request.client.host if request.client else "unknown"
        with Session(engine) as db:
            if not auth.reserve_attempt(db, name, peer):
                response = login_page(request, "Demasiados intentos. Intente más tarde.", 429)
                response.headers["Retry-After"] = str(auth.WINDOW)
                return response
            user = auth.authenticate(db, name, password)
            if not user:
                return login_page(request, "Credenciales incorrectas.", 401)
            raw = auth.new_session(db, user, request.cookies.get(auth.COOKIE))
        response = RedirectResponse("/", status_code=303)
        response.set_cookie(auth.COOKIE, raw, max_age=auth.TTL, secure=secure,
                            httponly=True, samesite="strict", path="/")
        response.delete_cookie(auth.LOGIN_CSRF, path="/login", secure=secure, httponly=True, samesite="strict")
        return response

    @app.post("/logout")
    def logout(request: Request, csrf: str = Form(..., max_length=128)):
        with Session(engine) as db:
            user, login = auth.current(db, request.cookies.get(auth.COOKIE))
            if not user or not auth.same(csrf, login.csrf_token):
                raise HTTPException(403, "Solicitud no válida")
            db.delete(login)
            db.commit()
        response = RedirectResponse("/", status_code=303)
        response.delete_cookie(auth.COOKIE, path="/", secure=secure, httponly=True, samesite="strict")
        return response

    @app.get("/admin", response_class=HTMLResponse)
    def admin(request: Request):
        with Session(engine) as db:
            user, login = auth.current(db, request.cookies.get(auth.COOKIE))
            if not user:
                return RedirectResponse("/login", status_code=303)
            if user.role != "admin":
                raise HTTPException(403, "Acceso restringido")
        return templates.TemplateResponse(request=request, name="admin.html", context={})

    @app.get("/healthz")
    def health():
        with engine.connect() as conn:
            conn.execute(text("SELECT id FROM applications LIMIT 1"))
            conn.execute(text("SELECT id FROM categories LIMIT 1"))
        return {"status": "ok"}

    return app

app = create_app()
